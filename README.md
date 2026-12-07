# Meridian Data — B2B Intelligence, Startup Launches, Jobs & Sponsorship Scrapers (Apify Store)

[![Apify Store](https://img.shields.io/badge/Apify%20Store-meridian--data-00AAFF?logo=apify&logoColor=white)](https://apify.com/meridian-data)
[![Python Client](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](./examples/python_quickstart.py)
[![MCP Ready](https://img.shields.io/badge/Apify%20MCP-Ready-6E56CF)](https://mcp.apify.com)
[![n8n Ready](https://img.shields.io/badge/n8n-Templates%20Included-EA4B71)](./examples/n8n)
[![Clay Compatible](https://img.shields.io/badge/Clay.com-API%20%26%20Enrichment-111827)](#-n8n--claycom-integration)
[![License: MIT](https://img.shields.io/badge/License-MIT-22C55E.svg)](./LICENSE)

Official client examples, **n8n automation templates**, **Clay.com workflows**, and **Model Context Protocol (MCP)** integration guides for [**Meridian Data**](https://apify.com/meridian-data) Apify Actors.

Built for **outbound growth teams, Clay power users, B2B media buyers, recruiting agencies, n8n builders, and AI agents** — pure HTTP/JSON extraction (`512 MB RAM`, zero hollow records, pay strictly per valid delivered row).

---

## Live Actors on Apify Store

| Actor | Target Sources & Signals | Key Use Cases | Recurring Mode | Pay-Per-Event Pricing |
| :--- | :--- | :--- | :--- | :--- |
| [**New SaaS & AI Launches Radar**](https://apify.com/meridian-data/new-saas-ai-launches-radar) | **Peerlist**, **Uneed**, **MicroLaunch**, **BetaList** — domains, upvotes, categories, founder handles, multi-launch flags | Daily Clay outbound to newly launched SaaS founders, VC deal sourcing | `onlyNew` incremental state | `$0.004 / record` (`$4 / 1k`) |
| [**AI & Startup Jobs Monitor**](https://apify.com/meridian-data/ai-tech-startup-jobs-monitor) | **AI-Jobs.net**, **Hiring.cafe**, **EchoJobs**, **Welcome to the Jungle** — USD-normalized salaries, seniority, remote flags, apply URLs | Technical recruiting pipelines, hiring-velocity sales triggers | `onlyNew` incremental state | `$0.002 / record` (`$2 / 1k`) |
| [**Newsletter Sponsorship Marketplace Scraper**](https://apify.com/meridian-data/newsletter-sponsorship-marketplace-scraper) | **Paved**, **Hecto**, **InboxReads** — subscribers, ad rates, estimated CPM (`$`), open/click rates, open slots, previous advertisers | B2B newsletter media buying, sponsor scouting, SaaS growth outreach | `onlyNew` incremental state | `$0.005 / record` (`$5 / 1k`) |
| [**AI & Automation Agency Leads Scraper**](https://apify.com/meridian-data/ai-automation-partners-scraper) | **Zapier**, **Make.com**, **n8n** certified partner directories — tiers, min budgets, reviews, multi-platform merge | Agency partnerships, B2B SaaS channel sales, AI implementation sourcing | Apify Schedules | `$0.004 / record` (`$4 / 1k`) |
| [**No-Code & Web App Agencies Scraper**](https://apify.com/meridian-data/nocode-web-app-agencies-scraper) | **Framer**, **Bubble.io**, **FlutterFlow**, **Glide** — badges, hourly & project budgets, projects count, booking links | Startup vendor sourcing, dev-tool partner recruitment | Apify Schedules | `$0.004 / record` (`$4 / 1k`) |
| [**Brazil Franchises Scraper (ABF)**](https://apify.com/meridian-data/brazil-franchises-abf-scraper) | **Portal do Franchising (ABF)** — investment range (`BRL`), fees, payback, royalties, business models, Selo de Excelência | Franchise consulting, commercial real estate, M&A research in Brazil | Apify Schedules | `$0.005 / record` (`$5 / 1k`) |

---

## Quick Start (Python, cURL & Node.js)

Replace `YOUR_APIFY_TOKEN` with your Apify API token ([Apify Console > Settings > API & Integrations](https://console.apify.com/account/integrations)).

### 1. Python (`apify-client`)

```bash
pip install apify-client
export APIFY_TOKEN="YOUR_APIFY_TOKEN"
python examples/python_quickstart.py --actor new-saas-ai-launches-radar --format csv --output launches.csv
```

Or embed directly:

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("meridian-data/newsletter-sponsorship-marketplace-scraper").call(
    run_input={"sources": ["paved", "hecto"], "minSubscribers": 10000, "maxItems": 25}
)
items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
print(f"Fetched {len(items)} newsletters")
```

### 2. cURL (Synchronous JSON Endpoint)

```bash
curl -X POST "https://api.apify.com/v2/acts/meridian-data~new-saas-ai-launches-radar/run-sync-get-dataset-items" \
  -H "Authorization: Bearer YOUR_APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["peerlist", "uneed", "microlaunch", "betalist"],
    "onlyNew": true,
    "monitorStateName": "daily-saas-radar",
    "maxItems": 20
  }'
```

### 3. Node.js (`apify-client`)

```javascript
import { ApifyClient } from "apify-client";

const client = new ApifyClient({ token: "YOUR_APIFY_TOKEN" });
const run = await client.actor("meridian-data/ai-automation-partners-scraper").call({
  platforms: ["zapier", "make", "n8n"],
  maxItems: 20,
});
const { items } = await client.dataset(run.defaultDatasetId).listItems();
console.log(items);
```

---

## Connect with Claude, ChatGPT & Cursor via Apify MCP

All 6 Actors work natively as live tools in **Claude Desktop**, **Cursor**, and **ChatGPT** over the official **Apify MCP Server** (`https://mcp.apify.com`).

1. Add `https://mcp.apify.com` to your MCP client and authorize with your Apify account.
2. Ask natural-language prompts such as:
   - *"Run `meridian-data/newsletter-sponsorship-marketplace-scraper` for Tech & AI newsletters under `$35` CPM with upcoming open slots."*
   - *"Use `meridian-data/new-saas-ai-launches-radar` to pull today's multi-platform AI launches on Peerlist and BetaList with founder handles."*
   - *"Query `meridian-data/ai-tech-startup-jobs-monitor` for remote Senior AI Engineer openings paying `$140k+` USD."*

---

## n8n & Clay.com Integration

Ready-to-import n8n workflows live in [`examples/n8n/`](./examples/n8n) using only official native nodes (**Manual Trigger → HTTP Request → Google Sheets**) with Sticky Note documentation:

- [`new-saas-launches-to-sheets.json`](./examples/n8n/new-saas-launches-to-sheets.json) — Incremental daily SaaS & AI launches (`onlyNew: true`) synced into Google Sheets.
- [`newsletter-sponsors-to-sheets.json`](./examples/n8n/newsletter-sponsors-to-sheets.json) — Newsletter ad rates, estimated CPM & previous advertisers synced to a media-buying sheet.
- [`ai-jobs-to-sheets.json`](./examples/n8n/ai-jobs-to-sheets.json) — Remote AI & startup jobs with normalized USD salaries (`onlyNew: true`) synced into Google Sheets.
- [`automation-agencies-to-sheets.json`](./examples/n8n/automation-agencies-to-sheets.json) — Multi-platform Zapier, Make.com & n8n certified agencies exported for outbound.

### Using with Clay.com

1. In Clay, add an **HTTP API** column or Apify integration pointing to `POST https://api.apify.com/v2/acts/meridian-data~<actor-slug>/run-sync-get-dataset-items`.
2. Pass `Authorization: Bearer YOUR_APIFY_TOKEN` and map returned fields (`domain`, `website`, `previousAdvertisers`, `tractionScore`, `leadQualityScore`, `salaryMinUsd`) directly into your waterfall enrichment columns.

---

## Sample Outputs (Clean Production JSON)

### 1. New SaaS & AI Launches Radar

```json
{
  "name": "Demoly",
  "tagline": "Turn Any Product into a Demo Video with AI Agent.",
  "website": "https://demoly.ai/",
  "domain": "demoly.ai",
  "platforms": ["peerlist", "microlaunch", "betalist"],
  "upvotes": 124,
  "commentsCount": 21,
  "categories": ["AI", "Productivity", "Video Editing"],
  "launchDate": "2026-11-30",
  "founders": ["Xavier Liu (@xavier_liu)", "Demoly", "demoly_ai"],
  "isMultiLaunch": true,
  "tractionScore": 90
}
```

### 2. Newsletter Sponsorship Marketplace Scraper

```json
{
  "name": "AI Fire",
  "website": "https://aifire.co",
  "domain": "aifire.co",
  "sources": ["paved"],
  "subscribersCount": 57000,
  "startingPriceUsd": 150,
  "sponsoredEmailPricesUsd": [150, 180, 200, 249, 399, 500, 750],
  "estimatedCpmUsd": 2.63,
  "nextOpenSlotDate": "2026-12-08",
  "openSlotsCount": 179,
  "previousAdvertisers": ["HubSpot", "Snyk", "Aircall", "Vultr"],
  "previousAdvertisersCount": 79,
  "isVerified": true,
  "valueScore": 90
}
```

### 3. AI & Automation Agency Leads Scraper

```json
{
  "name": "Codex Solutions International",
  "website": "https://codexsolutionsint.com/",
  "domain": "codexsolutionsint.com",
  "platforms": ["zapier", "make"],
  "isMultiPlatformPartner": true,
  "tiers": {
    "zapier": "Platinum",
    "make": "Silver"
  },
  "rating": 5,
  "reviewCount": 11,
  "minBudgetUsd": 100,
  "country": "United Kingdom",
  "city": "Birmingham",
  "leadQualityScore": 95
}
```

---

## Public Data & Compliance (GDPR / LGPD)

All **Meridian Data** Actors strictly aggregate publicly published directory pages, job boards, launch listings, and business sponsorship rate cards. They avoid login walls and personal consumer contacts, automatically strip tracking query parameters (`utm_*`, `ref`, `src`, `via`, `source`, `fbclid`, `gclid`), and validate numeric integrity prior to delivery. Users remain responsible for honoring applicable GDPR, LGPD, CCPA, and CAN-SPAM outreach regulations.

---

**License:** [MIT](./LICENSE) — Copyright © 2026 Meridian Data
