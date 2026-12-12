"""Pure parsing and normalization helpers for SAM.gov opportunity search + detail APIs."""
from __future__ import annotations

import html
import re
from typing import Any

_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
_PHONE_RE = re.compile(r"(?:\+?1[-.\s]?)?(?:\(\d{3}\)|\d{3})[-.\s]?\d{3}[-.\s]?\d{4}")
_NOISE_NAME_RE = re.compile(r",?\s*(?:PHONE|TEL|EMAIL|E-MAIL)\b.*$", re.IGNORECASE)

NOTICE_TYPE_LABELS = {
    "o": "Solicitation",
    "k": "Combined Synopsis/Solicitation",
    "p": "Presolicitation",
    "r": "Sources Sought",
    "s": "Special Notice",
    "a": "Award Notice",
    "g": "Sale of Surplus Property",
    "i": "Intent to Bundle Requirements",
    "u": "Justification (J&A)",
}


def strip_html(raw: str | None, max_len: int = 4000) -> str | None:
    if not raw:
        return None
    text = html.unescape(_TAG_RE.sub(" ", str(raw)))
    text = _WS_RE.sub(" ", text).strip()
    if not text:
        return None
    return text[:max_len]


def _extract_contact(poc: dict[str, Any]) -> dict[str, str | None]:
    raw_name = str(poc.get("fullName") or "").strip()
    email = str(poc.get("email") or "").strip() or None
    phone = str(poc.get("phone") or "").strip() or None

    if not email and raw_name:
        m = _EMAIL_RE.search(raw_name)
        if m:
            email = m.group(0)
    if not phone and raw_name:
        m = _PHONE_RE.search(raw_name)
        if m:
            phone = m.group(0)

    clean_name = _NOISE_NAME_RE.sub("", raw_name).strip(" ,;-") or None
    return {
        "type": str(poc.get("type") or "primary").lower(),
        "name": clean_name,
        "title": str(poc.get("title") or "").strip() or None,
        "email": email.lower() if email else None,
        "phone": phone,
    }


def _org_levels(hierarchy: list[dict[str, Any]] | None) -> tuple[str | None, str | None, str | None]:
    by_level: dict[int, str] = {}
    for entry in hierarchy or []:
        lvl = entry.get("level")
        name = str(entry.get("name") or "").strip()
        if isinstance(lvl, int) and name and lvl not in by_level:
            by_level[lvl] = name
    return by_level.get(1), by_level.get(2), by_level.get(3)


def _format_pop(pop: dict[str, Any] | None) -> str | None:
    if not isinstance(pop, dict):
        return None
    parts: list[str] = []
    for key in ("city", "state", "country"):
        val = pop.get(key)
        if isinstance(val, dict):
            val = val.get("name") or val.get("code")
        if val and str(val).strip():
            parts.append(str(val).strip())
    zip_code = str(pop.get("zip") or "").strip()
    if zip_code:
        parts.append(zip_code)
    return ", ".join(parts) or None


def normalize_opportunity(
    search_item: dict[str, Any],
    detail: dict[str, Any] | None = None,
) -> dict[str, Any]:
    opp_id = str(search_item.get("_id") or "").strip()
    data2 = (detail or {}).get("data2") or {}
    sol = data2.get("solicitation") or {}
    deadlines = sol.get("deadlines") or {}

    type_obj = search_item.get("type") or {}
    type_code = str(type_obj.get("code") or data2.get("type") or "").strip().lower() or None
    type_label = str(type_obj.get("value") or "").strip() or (NOTICE_TYPE_LABELS.get(type_code or "") if type_code else None)

    dept, agency, office = _org_levels(search_item.get("organizationHierarchy"))

    # NAICS codes (detail preferred, fallback empty)
    naics_codes: list[str] = []
    for entry in data2.get("naics") or []:
        codes = entry.get("code")
        if isinstance(codes, list):
            for c in codes:
                s = str(c).strip()
                if s and s not in naics_codes:
                    naics_codes.append(s)
        elif codes:
            s = str(codes).strip()
            if s and s not in naics_codes:
                naics_codes.append(s)

    # Contacts (primary preferred first)
    pocs_raw = data2.get("pointOfContact") or []
    contacts = [_extract_contact(p) for p in pocs_raw if isinstance(p, dict)]
    contacts.sort(key=lambda c: 0 if c["type"] == "primary" else 1)
    primary = contacts[0] if contacts else {}

    # Fallback createdBy/modifiedBy email if SAM.gov omitted pointOfContact email
    fallback_email = None
    for cand in ((detail or {}).get("modifiedBy"), (detail or {}).get("createdBy")):
        if cand and "@" in str(cand):
            fallback_email = str(cand).strip().lower()
            break

    # Description text (prefer detail full body, fallback search snippet)
    desc_raw = None
    det_descs = (detail or {}).get("description") or []
    if det_descs and isinstance(det_descs, list):
        desc_raw = det_descs[0].get("body")
    if not desc_raw:
        srch_descs = search_item.get("descriptions") or []
        if srch_descs and isinstance(srch_descs, list):
            desc_raw = srch_descs[0].get("content")

    # Award info (for award notices)
    award_obj = data2.get("award") or search_item.get("award") or {}
    award_amount = award_obj.get("amount") if isinstance(award_obj, dict) else None
    awardee_obj = award_obj.get("awardee") if isinstance(award_obj, dict) else None
    awardee_name = awardee_obj.get("name") if isinstance(awardee_obj, dict) else None

    set_aside = str(sol.get("setAside") or "").strip() or None
    if set_aside and set_aside.upper() == "NONE":
        set_aside = "NONE"

    return {
        "opportunityId": opp_id,
        "solicitationNumber": str(data2.get("solicitationNumber") or search_item.get("solicitationNumber") or "").strip() or None,
        "title": str(data2.get("title") or search_item.get("title") or "").strip(),
        "noticeTypeCode": type_code,
        "noticeType": type_label,
        "isActive": bool(search_item.get("isActive", True)) and not bool(search_item.get("isCanceled", False)),
        "department": dept,
        "agency": agency,
        "office": office,
        "naicsCode": naics_codes[0] if naics_codes else None,
        "naicsCodes": naics_codes,
        "pscCode": str(data2.get("classificationCode") or "").strip() or None,
        "setAside": set_aside,
        "postedDate": str((detail or {}).get("postedDate") or search_item.get("publishDate") or "").strip() or None,
        "modifiedDate": str((detail or {}).get("modifiedDate") or search_item.get("modifiedDate") or "").strip() or None,
        "responseDeadline": str(deadlines.get("response") or search_item.get("responseDate") or "").strip() or None,
        "placeOfPerformance": _format_pop(data2.get("placeOfPerformance")),
        "contactName": primary.get("name"),
        "contactTitle": primary.get("title"),
        "contactEmail": primary.get("email") or fallback_email,
        "contactPhone": primary.get("phone"),
        "allContacts": contacts,
        "awardAmount": award_amount,
        "awardee": awardee_name,
        "description": strip_html(desc_raw),
        "samUrl": f"https://sam.gov/opp/{opp_id}/view" if opp_id else None,
    }


def matches_set_aside(row: dict[str, Any], set_aside_filter: str) -> bool:
    needle = set_aside_filter.strip().lower()
    if not needle:
        return True
    val = str(row.get("setAside") or "").lower()
    return needle in val
