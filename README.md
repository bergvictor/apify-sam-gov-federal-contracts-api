# SAM.gov US Federal Contracts & Contracting Officers API

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/9U5cF5tRis4/maxresdefault.jpg)](https://youtu.be/9U5cF5tRis4)
> **Watch the live walkthrough:** [SAM.gov Federal Contracts & Contracting Officer Leads API ($3/1k | n8n + MCP Demo)](https://youtu.be/9U5cF5tRis4)

Fast, zero-proxy **SAM.gov federal contract opportunity scraper & Contracting Officer email/phone API** for GovCon teams, B2B proposal agencies, n8n workflows, Clay tables, and MCP AI agents — priced at **`$3 / 1,000` contracts** (`$0.003/contract` on Free; down to **`$1.80 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free SAM.gov Federal Contracts Lookup](https://vimplement-tools.pages.dev/sam-gov-contracts/)
> - **Glama-Verified Zero-Auth Remote MCP & `x402` USDC:** [15-Tool Remote MCP (`0` API keys, `v1.24.0`)](https://vimplement-tools.pages.dev/mcp-server/) · [Live `/api/mcp` Endpoint](https://vimplement-tools.pages.dev/api/mcp) · [`x402` Base Mainnet USDC (`$0.005–$0.01/call`)](https://vimplement-tools.pages.dev/x402/) · [OpenAPI 3.0.3](https://vimplement-tools.pages.dev/api/x402/openapi.json)
> - **Technical Guides, Comparison & MIT MCP:** [SAM.gov API Python Tutorial](https://vimplement-tools.pages.dev/guides/sam-gov-api-python-tutorial/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) · [GovCon & Public Tenders API Suite](https://vimplement-tools.pages.dev/govcon-tenders-api/) · [Standalone MIT GovCon MCP Server](https://github.com/bergvictor/govcon-mcp-server)
> - **Ecosystem & Done-For-You Builds:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Done-For-You 48h Automation Packages (`$499–$1,499`)](https://vimplement-tools.pages.dev/automation-packages/) · [Async `$299` SAM.gov Setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam)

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
- **Glama-Verified Healthy Zero-Auth Remote MCP (`0` API keys):** Prefer instant access without an Apify token? Connect directly to [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`claude mcp add --transport http vimplement-live https://vimplement-tools.pages.dev/api/mcp` — exposes **`sam_gov_contracts`** + 14 other live tools, `v1.24.0`).
- **Standalone MIT Local MCP Server:** [github.com/bergvictor/govcon-mcp-server](https://github.com/bergvictor/govcon-mcp-server) — zero-key open-source `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/govcon-mcp-server`) covering SAM.gov, EU/Norway TED, USASpending & US Federal Register.

## Zero-Friction Access: Remote MCP, `x402` Base USDC & Done-For-You Automation

Pick the integration layer that fits your workflow — from zero-auth agent previews to production GovCon bid pipelines:

- **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools, `v1.24.0`, `0` API keys):** Connect Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf straight to **[`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp)** (Streamable HTTP) to call **`sam_gov_contracts`** alongside 14 live GovCon, EU TED, SEC EDGAR, regulatory, and B2B tools with zero signup. Generate ready-to-paste client configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01/call`, zero signup):** Autonomous AI agents and proposal bots can call **[`/api/x402/sam`](https://vimplement-tools.pages.dev/x402/)** directly for **`$0.01` USDC/call** (up to `20` live active SAM.gov solicitations with Contracting Officer emails per call — zero accounts or API keys). Browse all 15 x402 routes at **[vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/)** or load the machine-readable **[OpenAPI 3.0.3 spec](https://vimplement-tools.pages.dev/api/x402/openapi.json)**.
- **Done-For-You 48-Hour n8n / MCP Automation Packages (`$499–$1,499`):** Want a production daily NAICS & set-aside bid router wired into n8n, Slack, HubSpot, Clay, or Salesforce with `onlyNew` deduplication and error alerting shipped async in 48 hours? View fixed-price packages at **[vimplement-tools.pages.dev/automation-packages/](https://vimplement-tools.pages.dev/automation-packages/)** (`$0` retainer, full workflow ownership), or request a lightweight **[`$299` async single-Actor SAM.gov preset](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam)**.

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

## Official Global MCP Registry, Remote MCP, `x402` & Automation Hubs

Connect this Actor alongside our **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools)**, **`x402` Base Mainnet USDC endpoints**, and all **22 Live APIs** in seconds:

- **Glama-Verified Healthy Zero-Auth Remote MCP (`15` live tools, `0` API keys):** [`https://vimplement-tools.pages.dev/api/mcp`](https://vimplement-tools.pages.dev/api/mcp) (`sam_gov_contracts` + 14 live tools) & [Interactive MCP Config Generator](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **`x402` Base Mainnet USDC Pay-Per-Call (`$0.005–$0.01/call`):** [vimplement-tools.pages.dev/x402/](https://vimplement-tools.pages.dev/x402/) (`$0.01/call` at `/api/x402/sam`, zero API keys) & [OpenAPI 3.0.3 Spec (`/api/x402/openapi.json`)](https://vimplement-tools.pages.dev/api/x402/openapi.json).
- **Official Global MCP Registry (`v1.24.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Standalone MIT GovCon MCP Server:** [github.com/bergvictor/govcon-mcp-server](https://github.com/bergvictor/govcon-mcp-server) — open-source zero-key `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/govcon-mcp-server`).
- **Technical Guides & Suite:** [SAM.gov API Python Tutorial](https://vimplement-tools.pages.dev/guides/sam-gov-api-python-tutorial/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) · [GovCon & Public Tenders API Suite](https://vimplement-tools.pages.dev/govcon-tenders-api/) — Python pagination, Contracting Officer extraction, and delta n8n monitoring.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [SAM.gov Federal Contracts Lookup](https://vimplement-tools.pages.dev/sam-gov-contracts/).
- **Done-For-You 48h Async Automation Packages (`$499–$1,499`):** [Fixed-price n8n, MCP, Slack & CRM builds](https://vimplement-tools.pages.dev/automation-packages/) — delivered async in 48 hours to 4 days with `onlyNew` dedup and full ownership (`$0` retainer), plus optional [`$299` async single-Actor SAM.gov setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=sam).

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
