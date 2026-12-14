# USASpending.gov Federal Contract Awards & Prime Winners

Fast, zero-proxy **USASpending.gov API v2 scraper** — extract awarded US federal contracts, prime contractor winners, exact USD award values, awarding agencies, NAICS codes, recompete expiration dates (`End Date`), and federal grants at **`$5 / 1,000` awards**.

Try a free live browser search (no signup) at **[vimplement-tools.pages.dev/usaspending-awards/](https://vimplement-tools.pages.dev/usaspending-awards/)**, then automate GovCon prime-contractor research & recompete tracking here.

## What This Actor Extracts

- **Official USASpending.gov API v2:** Direct JSON queries with zero browsers, zero proxies, and zero API keys required.
- **Contracts, IDVs & Federal Grants:** Switch `awardCategory` between `contracts`, `grants`, and `idvs` — filter by `naicsCodes` (`541511`, `541512`, `541330`), `keywords`, `recipientName` (track Palantir, Anduril, Booz Allen, IBM, or any prime), `agency`, and `minAwardAmountUsd`.
- **Recompete & Subcontracting Intelligence:** Extracts exact `awardAmountUsd`, `startDate`, `endDate` (recompete window), `awardType`, `state`, clean `description`, and direct `usaspending.gov/award/{id}` links.
- **Delta Monitoring (`onlyNew: true`):** Persists seen USASpending internal IDs in a named Apify Key-Value Store (`usaspending-seen`) so daily GovCon pipelines only emit and charge for newly reported awards.

## Transparent Pay-Per-Event Pricing

- **Actor start:** `$0.001`
- **Per extracted award (`award-extracted`):** `$0.005` (`$5` per `1,000` awards — already-seen `onlyNew` awards are free).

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

## Use with MCP (Claude Desktop, Cursor, Windsurf) & n8n

```text
https://mcp.apify.com/?actors=vimplement/usaspending-federal-contract-awards-api
```

## Official Global MCP Registry & Interactive Setup Hubs

Connect this Actor alongside all **20 Zero-Proxy Apify APIs** in seconds:

- **Official Global MCP Registry:** [`io.github.bergvictor/vimplement-mcp-toolkit`](https://registry.modelcontextprotocol.io/v0/servers?search=vimplement) — live listing in the official Model Context Protocol Registry.
- **Interactive MCP Config Generator:** [vimplement-tools.pages.dev/mcp-server/](https://vimplement-tools.pages.dev/mcp-server/) — 1-click copy configs for Claude Desktop, Cursor, VS Code, Windsurf, and n8n.
- **19 Free Importable n8n Workflows:** [vimplement-tools.pages.dev/n8n-templates/](https://vimplement-tools.pages.dev/n8n-templates/) — 1-click copy or download ready-to-import JSON templates (also on [GitHub](https://github.com/bergvictor/vimplement-mcp-toolkit)).
- **18 Free Live Browser Tools:** [vimplement-tools.pages.dev](https://vimplement-tools.pages.dev) — zero-signup live checkers across our GovCon, finance, healthcare & lead-gen APIs.
- **Done-For-You 48h Pipeline Setup (`$299` flat):** [Book a custom GovCon / Slack / HubSpot / n8n setup](https://www.vimplement.com/en/book?need=weekly-workflow&service=aiAutomation) — live in 48 hours, fixed price, no retainers.

---

### More Fast Zero-Proxy APIs by Victor (`vimplement` — 20 Total)
- **[SAM.gov US Federal Contracts API](https://apify.com/vimplement/sam-gov-federal-contracts-api)** (`$5/1k`) — Open US RFPs & `.gov`/`.mil` officer emails
- **[US Federal Register Rules & Executive Orders API](https://apify.com/vimplement/federal-register-rules-executive-orders-api)** (`$5/1k`) — Executive Orders, Final Rules & comment deadlines
- **[EU & Norway TED Public Tenders API](https://apify.com/vimplement/eu-ted-public-procurement-tenders-api)** (`$5/1k`) — Active EU/Nordic tenders & buyer emails
- **[SEC Form D Startup Funding Leads](https://apify.com/vimplement/sec-form-d-startup-funding-leads-api)** (`$8/1k`) — Private USD rounds, CEOs & phones
- **[ClinicalTrials.gov Studies & PI Contacts](https://apify.com/vimplement/clinicaltrials-gov-studies-contacts-api)** (`$4/1k`) — Recruiting biotech trials & emails
- **[FDA 510(k) Medical Devices & Recalls](https://apify.com/vimplement/openfda-medical-devices-recalls-api)** (`$4/1k`) — Clearances & Class I recalls
- **[Browse all 20 Zero-Proxy Apify APIs](https://apify.com/vimplement)** — GovCon, SEC EDGAR, FDA, jobs, docs, lead gen & AI search
