"""Quick smoke test calling B2B Data Hub's 5 public Apify MCP Actors via REST."""
from __future__ import annotations

import json
import os
import sys
import httpx

TOKEN = os.environ.get("APIFY_TOKEN", "").strip()
if not TOKEN:
    print("Set APIFY_TOKEN in your environment first.", file=sys.stderr)
    sys.exit(1)

ACTORS = [
    ("b2bdatahub~saudi-sfda-drugs-registry-scraper", {"scientificName": "PARACETAMOL", "maxItems": 3}),
    ("b2bdatahub~saudi-sfda-medical-devices-scraper", {"maxItems": 3}),
    ("b2bdatahub~saudi-sfda-licensed-establishments-scraper", {"maxItems": 3}),
    ("b2bdatahub~saudi-sfda-cosmetics-registry-scraper", {"maxItems": 3}),
    ("b2bdatahub~bahrain-gcc-customs-trade-scraper", {"maxItems": 3}),
]

with httpx.Client(timeout=90, headers={"Authorization": f"Bearer {TOKEN}"}) as client:
    for slug, payload in ACTORS:
        url = f"https://api.apify.com/v2/acts/{slug}/run-sync-get-dataset-items?format=json&clean=true"
        r = client.post(url, json=payload)
        items = r.json() if r.status_code in (200, 201) else []
        print(f"{slug}: HTTP {r.status_code} | {len(items)} items")
        if items:
            print("  Sample keys:", list(items[0].keys())[:8])
            print("  First item:", json.dumps(items[0], ensure_ascii=False)[:220])
