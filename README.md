# SAM.gov US Federal Contracts & Contracting Officers API

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/9U5cF5tRis4/maxresdefault.jpg)](https://youtu.be/9U5cF5tRis4)
> **Watch the live walkthrough:** [SAM.gov Federal Contracts & Contracting Officer Leads API ($5/1k | n8n + MCP Demo)](https://youtu.be/9U5cF5tRis4)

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

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **20 Zero-Proxy Apify APIs** in seconds:

- **Official Global MCP Registry:** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Cursor, VS Code, Windsurf, and n8n.
- **20 Free Importable n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **19 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [SAM.gov Federal Contracts Lookup](https://vimplement-tools.pages.dev/sam-gov-contracts/).
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom GovCon / Slack / HubSpot / Clay / n8n setup](https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 20 Total)
- **[USASpending.gov Federal Contract Awards API](https://apify.com/vimplement/usaspending-federal-contract-awards-api)** (`$5/1k`) — Awarded US contracts, prime winners & recompete dates
- **[US Federal Register Rules & Executive Orders API](https://apify.com/vimplement/federal-register-rules-executive-orders-api)** (`$5/1k`) — Executive Orders, Final Rules & comment deadlines
- **[EU & Norway TED Public Tenders API](https://apify.com/vimplement/eu-ted-public-procurement-tenders-api)** (`$5/1k`) — Active EU/Nordic tenders & buyer emails
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$4/1k`) — Live YES/NO odds, spreads & volume
- **[Norway Brreg Company & CEO Registry](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper)** (`$5/1k`) — Official Norwegian firms, startups & CEOs
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$3/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks
- **[Browse all 20 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — GovCon, SEC EDGAR, FDA, jobs, docs, lead gen & AI search
