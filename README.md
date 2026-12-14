# SAM.gov US Federal Contracts & Contracting Officers API

Fast, zero-proxy **SAM.gov federal contract opportunity scraper & Contracting Officer email/phone API** for GovCon teams, B2B proposal agencies, n8n workflows, Clay tables, and MCP AI agents.

Try a free live browser lookup (no signup) at **[vimplement-tools.pages.dev/sam-gov-contracts/](https://vimplement-tools.pages.dev/sam-gov-contracts/)**, then run bulk NAICS monitoring & delta alerts here at **`$5 / 1,000` contracts**.

## What This Actor Extracts

- **Zero API key & zero proxies:** Queries official `sam.gov` public search & opportunity detail APIs directly — 15–50 enriched opportunities in ~3–6 seconds.
- **Direct Contracting Officer Contacts:** Primary & secondary officer name, `.gov`/`.mil` email, and phone number (including regex recovery when phone/email are packed inside the name field).
- **Full GovCon Filtering:** Search by keyword (`queries`), `naicsCodes` (`541511`, `541512`, `541330`, etc.), `noticeTypes` (`o` Solicitation, `k` Combined Synopsis, `p` Presolicitation, `r` Sources Sought, `s` Special Notice, `a` Award), and `setAside` (`SBA`, `8A`, `SDVOSBC`, `WOSB`, `HUBZone`).
- **Delta Monitoring (`onlyNew: true`):** Persists seen opportunity IDs in a named Apify Key-Value Store (`sam-gov-seen`) so daily scheduled GovCon alerts only output and charge for newly posted contracts.
- **Clean Structured Fields:** Department -> Agency -> Office hierarchy, NAICS & PSC codes, response deadlines, place of performance, award amount & awardee, stripped plain-text descriptions, and direct `sam.gov/opp/{id}/view` links.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted contract (`contract-extracted`):** `$0.005` (`$5` per `1,000` contracts — filtered-out and previously seen `onlyNew` items are free).

## Example Input

```json
{
  "queries": ["software"],
  "naicsCodes": ["541511"],
  "noticeTypes": ["o", "k", "r"],
  "includeContactDetails": true,
  "onlyNew": false,
  "maxResults": 15
}
```

## Example Output Item

```json
{
  "opportunityId": "138dd925c0a8479bac5094a65782b9fe",
  "solicitationNumber": "W912HQ27S0008",
  "title": "USACE Aviation Program Office - Optic Application Development",
  "noticeTypeCode": "r",
  "noticeType": "Sources Sought",
  "isActive": true,
  "department": "DEPT OF DEFENSE",
  "agency": "DEPT OF THE ARMY",
  "office": "US ARMY CORPS OF ENGINEERS",
  "naicsCode": "541511",
  "naicsCodes": ["541511"],
  "pscCode": "DA01",
  "setAside": "SBA",
  "postedDate": "2026-12-12T12:23:20.809+00:00",
  "responseDeadline": "2027-01-26T00:00:00-04:00",
  "contactName": "STEPHEN A. KNOX",
  "contactEmail": "stephen.a.knox.civ@us.navy.mil",
  "contactPhone": "(717)605-6805",
  "samUrl": "https://sam.gov/opp/138dd925c0a8479bac5094a65782b9fe/view"
}
```

## Use with MCP (Claude Desktop, Cursor, Windsurf) & n8n

Connect directly via Apify's official MCP endpoint:

```text
https://mcp.apify.com/?actors=vimplement/sam-gov-federal-contracts-api
```

Grab **[15 Free n8n Workflows](https://github.com/bergvictor/vimplement-mcp-toolkit)** & Claude/Cursor MCP configs for all **[16+ Zero-Proxy Apify APIs](https://apify.com/vimplement)**, or try all **[14 Free Live Browser Tools](https://vimplement-tools.pages.dev)**.

---

### More Fast Zero-Proxy Actors by Victor (`vimplement`)
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO odds, spreads & volume
- **[Norway Brreg Company & CEO Registry](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper)** (`$5/1k`) — Official Norwegian firms, startups & CEOs
- **[AI Search (GEO) & llms.txt Auditor](https://apify.com/vimplement/ai-search-geo-llms-txt-readiness-auditor)** (`$5/1k`) — GPTBot/ClaudeBot & Schema score
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$3/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks

> **Need a custom Slack/HubSpot/Clay daily alert pipeline?** Book a $299 flat 48h setup: https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation
