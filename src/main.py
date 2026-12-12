"""Apify Actor entry point for SAM.gov US Federal Contracts & Contracting Officers API."""
from __future__ import annotations

import asyncio
from typing import Any

import httpx
from apify import Actor

from .parser import matches_set_aside, normalize_opportunity

SAM_SEARCH_URL = "https://sam.gov/api/prod/sgs/v1/search/"
SAM_DETAIL_URL = "https://sam.gov/api/prod/opps/v2/opportunities/{opp_id}"
HEADERS = {
    "User-Agent": "SamGovFederalContractsAPI/1.0 (+https://apify.com/vimplement)",
    "Accept": "application/hal+json, application/json, */*",
}
SEEN_KEY = "SEEN_OPPORTUNITY_IDS"


async def _search_sam(
    client: httpx.AsyncClient,
    *,
    query: str,
    naics_codes: list[str],
    notice_types: list[str],
    active_only: bool,
    target_count: int,
) -> list[dict[str, Any]]:
    collected: list[dict[str, Any]] = []
    page_size = min(100, max(25, target_count))
    max_pages = min(6, (target_count // page_size) + 2)

    for page in range(max_pages):
        params: dict[str, Any] = {
            "index": "opp",
            "page": page,
            "size": page_size,
            "sort": "-modifiedDate",
            "mode": "search",
            "is_active": "true" if active_only else "false",
        }
        if query:
            params["q"] = query
        if naics_codes:
            params["naics"] = ",".join(naics_codes)
        if notice_types:
            params["notice_type"] = ",".join(notice_types)

        try:
            r = await client.get(SAM_SEARCH_URL, params=params, timeout=20.0)
            r.raise_for_status()
            payload = r.json()
        except Exception as exc:
            Actor.log.warning(f"SAM.gov search error (q={query!r}, page={page}): {exc}")
            break

        batch = (payload.get("_embedded") or {}).get("results") or []
        if not batch:
            break
        collected.extend(batch)
        if len(batch) < page_size or len(collected) >= target_count:
            break

    return collected


async def _fetch_detail(
    client: httpx.AsyncClient,
    sem: asyncio.Semaphore,
    opp_id: str,
) -> dict[str, Any] | None:
    async with sem:
        try:
            r = await client.get(SAM_DETAIL_URL.format(opp_id=opp_id), timeout=15.0)
            if r.status_code == 200:
                return r.json()
        except Exception as exc:
            Actor.log.debug(f"Detail fetch skipped for {opp_id}: {exc}")
        return None


async def main() -> None:
    async with Actor:
        inp = await Actor.get_input() or {}
        queries = [str(q).strip() for q in (inp.get("queries") or []) if str(q).strip()]
        naics_codes = [str(n).strip() for n in (inp.get("naicsCodes") or []) if str(n).strip()]
        notice_types = [str(t).strip().lower() for t in (inp.get("noticeTypes") or []) if str(t).strip()]
        set_aside = str(inp.get("setAside") or "").strip()
        active_only = bool(inp.get("activeOnly", True))
        include_details = bool(inp.get("includeContactDetails", True)) or bool(set_aside)
        only_new = bool(inp.get("onlyNew", False))
        state_store_name = str(inp.get("stateStoreName") or "sam-gov-seen").strip() or "sam-gov-seen"
        max_results = max(1, min(500, int(inp.get("maxResults", 25))))
        max_concurrency = max(1, min(15, int(inp.get("maxConcurrency", 8))))

        search_queries = queries or [""]
        # Fetch extra candidates when set-aside or onlyNew filtering will drop some rows
        fetch_multiplier = 3 if (set_aside or only_new) else 1
        per_query_target = max(15, min(200, ((max_results * fetch_multiplier) // len(search_queries)) + 10))

        seen_store = None
        seen_ids: set[str] = set()
        if only_new:
            seen_store = await Actor.open_key_value_store(name=state_store_name)
            prev = await seen_store.get_value(SEEN_KEY)
            if isinstance(prev, list):
                seen_ids = {str(x) for x in prev}

        async with httpx.AsyncClient(headers=HEADERS, timeout=20.0) as client:
            batches = await asyncio.gather(
                *[
                    _search_sam(
                        client,
                        query=q,
                        naics_codes=naics_codes,
                        notice_types=notice_types,
                        active_only=active_only,
                        target_count=per_query_target,
                    )
                    for q in search_queries
                ]
            )

            unique_raw: list[dict[str, Any]] = []
            local_seen: set[str] = set()
            for batch in batches:
                for item in batch:
                    oid = str(item.get("_id") or "").strip()
                    if not oid or oid in local_seen or (only_new and oid in seen_ids):
                        continue
                    local_seen.add(oid)
                    unique_raw.append(item)

            # Cap candidate detail fetches while allowing headroom for setAside filtering
            candidate_cap = min(len(unique_raw), max_results * (3 if set_aside else 1))
            candidates = unique_raw[:candidate_cap]

            details: list[dict[str, Any] | None]
            if include_details and candidates:
                sem = asyncio.Semaphore(max_concurrency)
                details = await asyncio.gather(
                    *[_fetch_detail(client, sem, str(c.get("_id") or "")) for c in candidates]
                )
            else:
                details = [None] * len(candidates)

        final_rows: list[dict[str, Any]] = []
        for raw, det in zip(candidates, details):
            row = normalize_opportunity(raw, det)
            if not matches_set_aside(row, set_aside):
                continue
            final_rows.append(row)
            if len(final_rows) >= max_results:
                break

        if final_rows:
            await Actor.push_data(final_rows)
            try:
                await Actor.charge(event_name="contract-extracted", count=len(final_rows))
            except Exception:
                pass
            if only_new and seen_store is not None:
                seen_ids.update(r["opportunityId"] for r in final_rows if r.get("opportunityId"))
                await seen_store.set_value(SEEN_KEY, sorted(seen_ids)[-5000:])

        with_email = sum(1 for r in final_rows if r.get("contactEmail"))
        await Actor.set_value(
            "OUTPUT",
            {
                "ok": len(final_rows),
                "total": len(final_rows),
                "withContactEmail": with_email,
                "queries": queries,
                "naicsCodes": naics_codes,
                "onlyNew": only_new,
            },
        )
