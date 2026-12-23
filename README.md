# USASpending.gov Federal Contract Awards & Prime Winners

[![Watch 45s Live Demo on YouTube](https://img.youtube.com/vi/uVXlDTOy-Bs/maxresdefault.jpg)](https://youtu.be/uVXlDTOy-Bs)
> **Watch the live walkthrough:** [USASpending.gov Federal Contract Awards & Prime Winners API ($3/1k | n8n + MCP Demo)](https://youtu.be/uVXlDTOy-Bs)

Fast, zero-proxy **USASpending.gov API v2 scraper** — extract awarded US federal contracts, prime contractor winners, exact USD award values, awarding agencies, NAICS codes, recompete expiration dates (`End Date`), and federal grants at **`$3 / 1,000` awards** (`$0.003/award` on Free; down to **`$1.80 / 1,000`** on Gold — up to 40% off, `$0.00005` start, `$0/mo` minimum).

> **Try free & compare before you automate:**
> - **Free Live Browser Checker (zero signup):** [Free USASpending.gov Contract Awards Lookup](https://vimplement-tools.pages.dev/usaspending-awards/)
> - **BOFU Comparison, Guide & MIT MCP:** [GovCon & Public Tenders API Suite (USASpending + SAM.gov + EU TED)](https://vimplement-tools.pages.dev/govcon-tenders-api/) · [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) · [Standalone MIT GovCon MCP Server](https://github.com/bergvictor/govcon-mcp-server)
> - **Ecosystem & Setup:** [22 Free Tools](https://vimplement-tools.pages.dev) · [22 MIT n8n Workflows](https://vimplement-tools.pages.dev/n8n-templates/) · [22 Live APIs](https://apify.com/vimplement) · [Async Done-For-You 48h Setup (`$299` flat)](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon)

## Why Use This API vs `$5,000–$15,000/yr` GovWin & Bloomberg Gov

| Feature | This Actor (`vimplement`) | GovWin / Bloomberg Gov | DIY `usaspending.gov` Scripts |
| --- | --- | --- | --- |
| **Pricing** | **`$3 / 1,000` awards** (`$0.003/award`; Gold **`$1.80/1k`**, `$0.00005` start, `$0/mo`) | `$5,000–$15,000/yr` annual contract | Engineering & maintenance time |
| **Coverage & Source** | **Official USASpending.gov API v2 (contracts, grants, IDVs)** | Enterprise portal / tiered add-ons | Verbose nested JSON POST payloads |
| **Proxies / API Keys** | **None required** | Enterprise login / gated API tier | Manual pagination & retry logic |
| **Recompete Intelligence** | **Prime winner, USD value, agency, NAICS & `endDate`** | Web portal / manual CSV exports | Custom field normalization |
| **Delta Deduplication (`onlyNew`)** | **Built-in KV store (`usaspending-seen`, dupes free)** | Email digests only | DIY state database |
| **MCP + n8n Native** | **Yes** (Official MCP Registry + MIT n8n workflows) | No native MCP | Custom HTTP glue |

## 10-Second Claude Code / Cursor MCP Setup

Add this to Claude Desktop, Claude Code, Cursor, VS Code, or Windsurf (or generate multi-Actor configs at **[vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/)**):

```json
{
  "mcpServers": {
    "usaspending-awards": {
      "type": "http",
      "url": "https://mcp.apify.com/?actors=vimplement/usaspending-federal-contract-awards-api",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

- **n8n Synchronous Endpoint:** `POST https://api.apify.com/v2/acts/vimplement~usaspending-federal-contract-awards-api/run-sync-get-dataset-items`
- **Standalone MIT Local MCP Server:** [github.com/bergvictor/govcon-mcp-server](https://github.com/bergvictor/govcon-mcp-server) — zero-key open-source `stdio` MCP server (`io.github.bergvictor/govcon-mcp-server`) covering USASpending, SAM.gov, EU/Norway TED & Federal Register.
- **Optional Done-For-You 48h Async GovCon Pipeline (`$299` flat):** [Request an async daily award & recompete alert pipeline wired into Slack, HubSpot, Clay, or n8n](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon) — `$0` retainer, no calls required.

## What This Actor Extracts

- **Official USASpending.gov API v2:** Direct JSON queries with zero browsers, zero proxies, and zero API keys required.
- **Contracts, IDVs & Federal Grants:** Switch `awardCategory` between `contracts`, `grants`, and `idvs` — filter by `naicsCodes` (`541511`, `541512`, `541330`), `keywords`, `recipientName` (track Palantir, Anduril, Booz Allen, IBM, or any prime), `agency`, and `minAwardAmountUsd`.
- **Recompete & Subcontracting Intelligence:** Extracts exact `awardAmountUsd`, `startDate`, `endDate` (recompete window), `awardType`, `state`, clean `description`, and direct `usaspending.gov/award/{id}` links.
- **Delta Monitoring (`onlyNew: true`):** Persists seen USASpending internal IDs in a named Apify Key-Value Store (`usaspending-seen`) so daily GovCon pipelines only emit and charge for newly reported awards.

## Transparent Pay-Per-Event Pricing

- **Actor start (`apify-actor-start`):** `$0.00005` per run (per GB memory, min 1 event)
- **Per extracted award (`award-extracted`):** already-seen `onlyNew` awards are free, with automatic Apify tier discounts up to **40% off**

| Apify Plan Tier | Per Award (`award-extracted`) | Per 1,000 Awards | Volume Discount |
| --- | --- | --- | --- |
| **FREE** | `$0.003` | **`$3.00`** | Standard |
| **BRONZE** | `$0.00255` | **`$2.55`** | 15% off |
| **SILVER** | `$0.0021` | **`$2.10`** | 30% off |
| **GOLD / PLATINUM / DIAMOND** | `$0.0018` | **`$1.80`** | **40% off** |

> **Cost example:** Extracting `1,000` USASpending.gov federal contract awards, prime winners & recompete dates costs **`$3.00`** on Free (or **`$1.80`** on Gold) + `$0.00005` start — vs `$5,000–$15,000/yr` on GovWin or Bloomberg Gov.

## Example Input

```json
{
  "awardCategory": "contracts",
  "naicsCodes": ["541511"],
  "minAwardAmountUsd": 500000,
  "daysBack": 120,
  "maxResults": 15
}
```

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **22 Live APIs** in seconds:

- **Official Global MCP Registry (`v1.22.0`):** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Claude Code, Cursor, VS Code, Windsurf, and n8n.
- **22 Free MIT n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **Standalone MIT GovCon MCP Server:** [github.com/bergvictor/govcon-mcp-server](https://github.com/bergvictor/govcon-mcp-server) — open-source zero-key `stdio` MCP server in the Official Global MCP Registry (`io.github.bergvictor/govcon-mcp-server`).
- **Technical Guide:** [SAM.gov + EU TED Automated n8n Alerts Guide](https://vimplement-tools.pages.dev/guides/sam-gov-eu-ted-tenders-n8n-alerts/) — wire federal contract awards, recompetes, and active solicitations into automated n8n workflows.
- **22 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers including our [USASpending.gov Contract Awards Lookup](https://vimplement-tools.pages.dev/usaspending-awards/).
- **Optional Done-For-You 48h Async Pipeline Setup (`$299` flat):** [Request an async USASpending / GovCon Slack, HubSpot, Clay, or n8n setup](https://vimplement-tools.pages.dev/dfy-setup/?preset=govcon) — delivered async in 48 hours, fixed price, no calls or retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 22 Live APIs)
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$3/1k`) — Open US RFPs & `.gov`/`.mil` officer emails
- **[US Federal Register Rules & Executive Orders API](https://apify.com/vimplement/federal-register-rules-executive-orders-api)** (`$2.50/1k`) — Executive Orders, Final Rules & comment deadlines
- **[EU & Norway TED Public Tenders API](https://apify.com/vimplement/eu-ted-public-procurement-tenders-api)** (`$3/1k`) — Active EU/Nordic tenders & buyer emails
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$4/1k`) — Private USD rounds, CEOs & phones
- **[ClinicalTrials.gov Studies & PI Contacts](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api)** (`$2.50/1k`) — Recruiting biotech trials & emails
- **[FDA 510(k) Medical Devices & Recalls](https://apify.com/vimplement/openfda-medical-devices-recalls-api)** (`$2.50/1k`) — Clearances & Class I recalls
- **[Browse all 22 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — GovCon, SEC EDGAR, FDA, jobs, docs, lead gen & AI search
