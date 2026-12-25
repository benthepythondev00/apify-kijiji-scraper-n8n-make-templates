#!/usr/bin/env python3
"""Zero-dependency Python 3.10+ quickstart for Kijiji Scraper - Canada Listings Data on Apify.

Usage:
    APIFY_TOKEN=apify_api_... python3 examples/search_kijiji.py
"""
import json
import os
import sys
import urllib.request

token = os.environ.get("APIFY_TOKEN", "").strip()
if not token:
    sys.exit("Set APIFY_TOKEN from https://console.apify.com/settings/integrations")

url = (
    "https://api.apify.com/v2/acts/benthepythondev~kijiji-scraper/"
    "run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.10"
)
payload = {
    "searchUrls": ["https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273"],
    "maxResults": 10,
    "maxPages": 1,
}

req = urllib.request.Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
    },
    method="POST",
)
with urllib.request.urlopen(req, timeout=180) as resp:
    items = json.loads(resp.read().decode("utf-8"))

print(f"Fetched {len(items)} Kijiji listings:")
for row in items[:5]:
    print(f"- ${row.get('price')} {row.get('currency', 'CAD')} | {row.get('bedrooms')}bd | {str(row.get('title', '')).strip()} | {row.get('url')}")
