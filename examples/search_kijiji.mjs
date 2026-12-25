#!/usr/bin/env node
/**
 * Zero-dependency Node.js 18+ quickstart for Kijiji Scraper - Canada Listings Data on Apify.
 * Usage: APIFY_TOKEN=apify_api_... node examples/search_kijiji.mjs
 */

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error("Set APIFY_TOKEN from https://console.apify.com/settings/integrations");
  process.exit(1);
}

const url =
  "https://api.apify.com/v2/acts/benthepythondev~kijiji-scraper/run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.10";

const payload = {
  searchUrls: ["https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273"],
  maxResults: 10,
  maxPages: 1,
};

const res = await fetch(url, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${token}`,
    "Content-Type": "application/json",
    Accept: "application/json",
  },
  body: JSON.stringify(payload),
});

if (!res.ok) {
  console.error(`HTTP ${res.status}: ${(await res.text()).slice(0, 300)}`);
  process.exit(1);
}

const items = await res.json();
console.log(`Fetched ${items.length} Kijiji listings:`);
for (const row of items.slice(0, 5)) {
  console.log(`- $${row.price} ${row.currency || "CAD"} | ${row.bedrooms ?? "?"}bd | ${row.title?.trim()} | ${row.url}`);
}
