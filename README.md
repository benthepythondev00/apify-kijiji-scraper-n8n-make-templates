# Kijiji Scraper - Canada Listings Data n8n Workflows & Make.com Blueprints (Apify, MIT)

**Last updated:** 2026-12-25 | **Author:** [benthepythondev00](https://github.com/benthepythondev00) | **License:** MIT | **Actor:** [benthepythondev/kijiji-scraper](https://apify.com/benthepythondev/kijiji-scraper)

## What is this Kijiji n8n & Make.com template kit?

This MIT-licensed repository provides 3 ready-to-import n8n workflow JSON files, 3 Make.com scenario blueprints, and zero-dependency cURL, Node.js, and Python quickstarts for [Kijiji Scraper - Canada Listings Data](https://apify.com/benthepythondev/kijiji-scraper) (`benthepythondev/kijiji-scraper`, ID `Y9ykd146zm29DbGyh`) on Apify. Import any file directly into n8n or Make.com to automate Canadian rental deal alerts, For-Rent-By-Owner (FSBO) landlord lead scoring, and multi-city rent benchmarks without writing a scraper or logging into Kijiji.

## Which workflow templates are included?

| Workflow | n8n File | Make.com Blueprint | What It Automates |
| --- | --- | --- | --- |
| Rental Deal Alerts | `workflows/n8n/kijiji-rental-deal-alerts.json` | `workflows/make/kijiji-rental-deal-alerts.blueprint.json` | Runs every 6 hours, sorts by CAD price, flags pet-friendly, heat-included, and organic listings under $1,800 CAD |
| FSBO Landlord Lead Scorer | `workflows/n8n/kijiji-fsbo-landlord-leads.json` | `workflows/make/kijiji-fsbo-landlord-leads.blueprint.json` | Runs daily, isolates For-Rent-By-Owner (`ownr`) listings, computes a 0-100 lead completeness score for CRM/Airtable |
| Canada Multi-City Market Digest | `workflows/n8n/kijiji-canada-market-digest.json` | `workflows/make/kijiji-canada-market-digest.blueprint.json` | Runs weekly across Toronto + Vancouver URLs, calculates median CAD rent, FSBO count, and pet-friendly count |

## How do you import into n8n or Make.com?

### Import into n8n
1. Open your n8n canvas, click the top-right menu (`...`), and choose **Import from File**.
2. Select one of the JSON files in `workflows/n8n/`.
3. Set the `APIFY_TOKEN` environment variable in n8n (token from [Apify Integrations](https://console.apify.com/settings/integrations)).
4. Paste your filtered Kijiji.ca search URL(s) in the **Set** node and attach Slack, Telegram, Google Sheets, Airtable, or Postgres after the **Code** node.

### Import into Make.com
1. Create a new Scenario in Make.com, click `...` in the bottom toolbar, and select **Import Blueprint**.
2. Upload one of the `.blueprint.json` files from `workflows/make/`.
3. Replace `{{YOUR_APIFY_TOKEN}}` in the HTTP module's `Authorization: Bearer ...` header with your Apify API token.
4. Connect your destination module (Google Sheets, HubSpot, Slack, or Webhook) after the `SetVariables` module.

## How do you call the Apify Actor from cURL, Node.js, or Python?

```bash
export APIFY_TOKEN="apify_api_..."
bash examples/curl_quickstart.sh
node examples/search_kijiji.mjs
python3 examples/search_kijiji.py
```

All quickstarts pass `maxTotalChargeUsd=0.10` so test runs have a hard spend cap.

## What does live Kijiji Scraper output look like?

Captured from live Apify run `AekC5DcEkxpjo0FTw` (2026-12-11, dataset `pmQPA4kXOpiVA3Qoz`, full 3-item response in `examples/live-sample-response.json`):

```json
{
  "id": "1747377799",
  "title": "Bright studio apartment with parking ",
  "price": 1300,
  "currency": "CAD",
  "location_name": "City of Toronto",
  "address": "Droxford Ave, Scarborough, ON, M1R2C7",
  "latitude": 43.74266,
  "longitude": -79.2918,
  "bedrooms": "0",
  "bathrooms": 1,
  "unit_type": "basement-apartment",
  "for_rent_by": "ownr",
  "pets_allowed": "limited",
  "poster_id": "1005240455",
  "ad_source": "ORGANIC",
  "image_count": 9,
  "activation_date": "2026-12-11T23:06:03.000Z",
  "url": "https://www.kijiji.ca/v-apartments-condos/city-of-toronto/bright-studio-apartment-with-parking/1747377799"
}
```

## How much does Kijiji Scraper cost on Apify?

Live pay-per-event pricing verified from the Apify API on 2026-12-25 (30-day public run record: 27 succeeded, 0 failed):

| Apify Plan | Price per Listing | Cost per 1,000 Listings | Actor Start Fee |
| --- | --- | --- | --- |
| Free | $0.003 | $3.00 | $0.00005 |
| Bronze | $0.0027 | $2.70 | $0.000045 |
| Silver | $0.00255 | $2.55 | $0.0000425 |
| Gold | $0.0024 | $2.40 | $0.00004 |

## How do you validate all templates offline?

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

The test suite validates every n8n workflow JSON, executes every n8n Code node in Node.js against `examples/live-sample-response.json`, checks every Make.com blueprint, and validates `schema.jsonld` and `llms.txt`.

## Related Resources

- [Apify Actor Store Page](https://apify.com/benthepythondev/kijiji-scraper)
- [MIT MCP Wrapper Kit for Kijiji Scraper (Claude, Cursor, VS Code, Windsurf, Codex)](https://github.com/benthepythondev00/apify-kijiji-scraper-mcp)
