#!/usr/bin/env bash
set -euo pipefail

: "${APIFY_TOKEN:?Set APIFY_TOKEN from https://console.apify.com/settings/integrations}"

curl -sS -X POST \
  "https://api.apify.com/v2/acts/benthepythondev~kijiji-scraper/run-sync-get-dataset-items?clean=true&format=json&maxTotalChargeUsd=0.10" \
  -H "Authorization: Bearer ${APIFY_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{
    "searchUrls": [
      "https://www.kijiji.ca/b-apartments-condos/city-of-toronto/c37l1700273"
    ],
    "maxResults": 10,
    "maxPages": 1
  }'
