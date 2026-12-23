# SAM.gov US Federal Contracts & Contracting Officers API

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/9U5cF5tRis4/maxresdefault.jpg)](https://youtu.be/9U5cF5tRis4)
> **Watch the live walkthrough:** [SAM.gov Federal Contracts & Contracting Officer Leads API ($3/1k | n8n + MCP Demo)](https://youtu.be/9U5cF5tRis4)

Fast, zero-proxy **SAM.gov federal contract opportunity scraper & Contracting Officer email/phone API** for GovCon teams, B2B proposal agencies, n8n workflows, Clay tables, and MCP AI agents — priced at **`$3 / 1,000` contracts** (`$0.003/contract` on Free; down to **`$1.80 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free SAM.gov Federal Contracts Lookup](https://vimplement-tools.pages.dev/sam-gov-contracts/)
> - **Technical Guides & Comparisons:** [SAM.gov API Python Tutorial](https://vimplement-tools.pages.dev/guides/sam-gov-api-python-tutorial/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) · [GovCon & Public Tenders API Suite (SAM.gov + EU TED + USASpending)](https://vimplement-tools.pages.dev/govcon-tenders-api/)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Async Done-For-You 48h Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam)

## Why Use This API vs `$5,000–$15,000/yr` GovWin & BidNet

| Feature | This Actor (`vimplement`) | GovWin / BidNet | DIY `sam.gov` Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$3 / 1,000` contracts** (`$0.003/contract`; Gold **`$1.80/1k`**, `$0.00005` start, `$0/mo`) | `$5,000–$15,000/yr` annual contract | Engineering & maintenance time |
| **Proxies / API Keys** | **None required** (direct `sam.gov` APIs) | Enterprise login / gated API add-on | SAM API key, quota limits & retries |
| **Officer Contacts** | **Name, `.gov`/`.mil` email & phone + regex recovery** | Manual portal / export seat | Extra per-notice detail calls |
| **Pre-Billing Filters** | **Keywords, `naicsCodes`, `noticeTypes`, `setAside` (filtered-out = free)** | Portal UI saved searches | Pull & discard non-matching notices |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`sam-gov-seen`)** | Email digests only | DIY state database |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | Custom HTTP glue |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "sam-gov-contracts": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/sam-gov-federal-contracts-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~sam-gov-federal-contracts-api/run-sync-get-dataset-items`
- **Optional Done-For-You 48h Async GovCon Pipeline (`$299` flat):** [Request an async daily NAICS alerts pipeline wired into Slack, HubSpot, Clay, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam) — `$0` retainer, no calls required.

## What This Actor Extracts

- **Zero API key & zero proxies:** Queries official `sam.gov` public search & opportunity detail APIs directly — 15–50 enriched opportunities in ~3–6 seconds.
- **Direct Contracting Officer Contacts:** Primary & secondary officer name, `.gov`/`.mil` email, and phone number (including regex recovery when phone/email are packed inside the name field).
- **Full GovCon Filtering:** Search by keyword (`queries`), `naicsCodes` (`541511`, `541512`, `541330`, etc.), `noticeTypes` (`o` Solicitation, `k` Combined Synopsis, `p` Presolicitation, `r` Sources Sought, `s` Special Notice, `a` Award), and `setAside` (`SBA`, `8A`, `SDVOSBC`, `WOSB`, `HUBZone`).
- **Delta Monitoring (`onlyNew: true`):** Persists seen opportunity IDs in a named Apify Key-Value Store (`sam-gov-seen`) so daily scheduled GovCon alerts only output and charge for newly posted contracts.
- **Clean Structured Fields:** Department -> Agency -> Office hierarchy, NAICS & PSC codes, response deadlines, place of performance, award amount & awardee, stripped plain-text descriptions, and direct `sam.gov/opp/{id}/view` links.

## Transparent Pay-Per-Event Pricing

- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per extracted contract (`contract-extracted`):** filtered-out and previously seen `onlyNew` items are free, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Contract (`contract-extracted`) | Per 1,000 Contracts | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.003` | **`$3.00`** | Standard |
| **BRONZE** | `$0.00255` | **`$2.55`** | 15% off |
| **SILVER** | `$0.0021` | **`$2.10`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0018` | **`$1.80`** | **40% off** |

> **Cost example:** Extracting `1,000` SAM.gov federal contract opportunities with Contracting Officer emails & phones costs **`$3.00`** on Free (or **`$1.80`** on Gold) + `$0.00005` start — vs `$5,000–$15,000/yr` GovWin / BidNet contracts.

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

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Technical Guides:** [SAM.gov API Python Tutorial](https://vimplement-tools.pages.dev/guides/sam-gov-api-python-tutorial/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) — Python pagination, Contracting Officer extraction, and delta n8n monitoring.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [SAM.gov Federal Contracts Lookup](https://vimplement-tools.pages.dev/sam-gov-contracts/).
- **Optional Done-For-You 48h Async Pipeline Setup (`$299` flat):** [Request an async SAM.gov / GovCon Slack, HubSpot, Clay, or n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam) — delivered async in 48 hours, fixed price, no calls or retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[USASpending.gov Federal Contract Awards API](https://apify.com/vimplement/usaspending-federal-contract-awards-api)** (`$3/1k`) — Awarded US contracts, prime winners & recompete dates
- **[US Federal Register Rules & Executive Orders API](https://apify.com/vimplement/federal-register-rules-executive-orders-api)** (`$2.50/1k`) — Executive Orders, Final Rules & comment deadlines
- **[EU & Norway TED Public Tenders API](https://apify.com/vimplement/eu-ted-public-procurement-tenders-api)** (`$3/1k`) — Active EU/Nordic tenders & buyer emails
- **[Kalshi & Polymarket Prediction Markets API](https://apify.com/vimplement/kalshi-polymarket-prediction-markets-api)** (`$2.50/1k`) — Live YES/NO odds, spreads & volume
- **[Norway Brreg Company & CEO Registry](https://apify.com/vimplement/norway-brreg-company-lead-registry-scraper)** (`$2.50/1k`) — Official Norwegian firms, startups & CEOs
- **[B2B Email MX/SPF/DMARC Verifier](https://apify.com/vimplement/b2b-email-mx-smtp-deliverability-verifier)** (`$1.50/1k`) — Live deliverability & provider check
- **[PDF & Document to Markdown](https://apify.com/vimplement/document-to-markdown)** (`$4/1k`) — OCR, tables & RAG chunks
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — GovCon, SEC EDGAR, FDA, jobs, docs, lead gen & AI search
