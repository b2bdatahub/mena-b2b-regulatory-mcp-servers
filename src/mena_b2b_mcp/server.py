"""FastMCP stdio server exposing B2B Data Hub's 5 public MENA & GCC Apify Actors.

Starts cleanly and responds to MCP `initialize` and `tools/list` introspection
WITHOUT requiring APIFY_TOKEN to be set. APIFY_TOKEN is validated lazily only
when a tool is invoked.
"""

from __future__ import annotations

import json
import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("mena-b2b-regulatory-mcp")

APIFY_SYNC_URL = (
    "https://api.apify.com/v2/acts/b2bdatahub~{slug}"
    "/run-sync-get-dataset-items"
)


async def _call_actor(slug: str, payload: dict[str, Any]) -> str:
    """Invoke a public B2B Data Hub Apify Actor synchronously via REST."""
    token = os.getenv("APIFY_TOKEN", "").strip()
    if not token:
        return json.dumps(
            {
                "error": "APIFY_TOKEN is not set.",
                "how_to_fix": (
                    "Set the APIFY_TOKEN environment variable using a free or paid "
                    "Apify API token from https://console.apify.com/settings/integrations. "
                    "Free Apify accounts include up to 25 verified records per run."
                ),
            },
            indent=2,
        )

    url = APIFY_SYNC_URL.format(slug=slug)
    try:
        async with httpx.AsyncClient(timeout=120.0) as client:
            resp = await client.post(
                url,
                params={"format": "json", "clean": "true"},
                headers={"Authorization": f"Bearer {token}"},
                json=payload,
            )
            if resp.status_code not in (200, 201):
                return json.dumps(
                    {
                        "error": f"Apify API returned HTTP {resp.status_code}",
                        "actor": f"b2bdatahub/{slug}",
                        "details": resp.text[:500],
                    },
                    indent=2,
                )
            records = resp.json()
            return json.dumps(
                {
                    "actor": f"b2bdatahub/{slug}",
                    "count": len(records) if isinstance(records, list) else 1,
                    "records": records,
                },
                indent=2,
                ensure_ascii=False,
            )
    except httpx.HTTPError as exc:
        return json.dumps(
            {
                "error": f"HTTP request failed: {type(exc).__name__}",
                "actor": f"b2bdatahub/{slug}",
                "message": str(exc),
            },
            indent=2,
        )


def _clamp_items(max_items: int) -> int:
    return max(1, min(int(max_items), 1000))


@mcp.tool()
async def search_saudi_sfda_drugs(
    search_query: str = "",
    max_items: int = 10,
) -> str:
    """Search official Saudi SFDA registered human drugs (9,200+ records).

    Returns structured public regulatory & B2B data including register number,
    commercial trade name, active ingredient (scientific name), public SAR price,
    ATC codes, licensed Saudi distributor/agent, global manufacturers, and
    authorization/marketing status. Zero personal PII.

    Args:
        search_query: Optional commercial trade name filter (e.g. PANADOL, AUGMENTIN, ORTHOVISC).
        max_items: Maximum drug records to return (1-1000; free Apify accounts cap cleanly at 25).
    """
    payload: dict[str, Any] = {
        "maxItems": _clamp_items(max_items),
        "includeDetails": True,
    }
    if search_query.strip():
        payload["tradeName"] = search_query.strip()
    return await _call_actor("saudi-sfda-drugs-registry-scraper", payload)


@mcp.tool()
async def search_saudi_sfda_medical_devices(
    search_query: str = "",
    max_items: int = 10,
) -> str:
    """Search official Saudi SFDA Medical Devices & MDMA authorizations (158,800+ records).

    Returns structured public MedTech regulatory records including MDMA authorization
    number, device listing number, brand name, risk classification, Authorized
    Representative (ARL) license, global manufacturer, expiry date, and status.
    Zero personal PII.

    Args:
        search_query: Optional medical device brand or product name filter (e.g. Ultrasound, Stent).
        max_items: Maximum device records to return (1-1000; free Apify accounts cap cleanly at 25).
    """
    payload: dict[str, Any] = {
        "maxItems": _clamp_items(max_items),
        "includeDetails": True,
    }
    if search_query.strip():
        payload["productName"] = search_query.strip()
    return await _call_actor("saudi-sfda-medical-devices-scraper", payload)


@mcp.tool()
async def search_saudi_sfda_facilities(
    search_query: str = "",
    max_items: int = 10,
) -> str:
    """Search official Saudi SFDA licensed B2B establishments & factories (28,100+ records).

    Returns strictly corporate public regulatory data including SFDA license number,
    company name, Saudi Commercial Registration (CR / Unified 700) number, license
    category, sector, city, and license expiry date. Zero personal PII.

    Args:
        search_query: Optional company name filter (Arabic or English).
        max_items: Maximum facility records to return (1-1000; free Apify accounts cap cleanly at 25).
    """
    payload: dict[str, Any] = {
        "maxItems": _clamp_items(max_items),
        "includeDetails": True,
    }
    if search_query.strip():
        payload["companyNameAR"] = search_query.strip()
    return await _call_actor("saudi-sfda-licensed-establishments-scraper", payload)


@mcp.tool()
async def search_saudi_sfda_cosmetics(
    search_query: str = "",
    max_items: int = 10,
) -> str:
    """Search official Saudi SFDA eCosma listed cosmetics & perfumes (3.2M+ records).

    Returns structured cosmetic compliance records including SFDA notification number,
    product name, brand name, EAN/GTIN barcode, category, Saudi importer, manufacturer,
    package volume, unit, and review status. Zero personal PII.

    Args:
        search_query: Optional English cosmetic or fragrance product name filter.
        max_items: Maximum cosmetic records to return (1-1000; free Apify accounts cap cleanly at 25).
    """
    payload: dict[str, Any] = {
        "maxItems": _clamp_items(max_items),
        "includeDetails": True,
    }
    if search_query.strip():
        payload["productName"] = search_query.strip()
    return await _call_actor("saudi-sfda-cosmetics-registry-scraper", payload)


@mcp.tool()
async def search_bahrain_gcc_customs(
    hs_code: str = "",
    search_query: str = "",
    max_items: int = 10,
) -> str:
    """Search official Bahrain & GCC Customs HS-code import statistics (870,000+ records).

    Returns bilingual EN/AR commodity descriptions, 8-digit HS codes, origin countries,
    BHD/USD CIF import values, weights (kg), quantities, and periods sorted by highest
    USD import value first. Zero personal PII.

    Args:
        hs_code: Optional HS code prefix (e.g. 87 for vehicles, 30 for pharma, 84 for machinery).
        search_query: Optional English commodity keyword (e.g. MOTORCYCLES, MEDICAMENTS, SOLAR).
        max_items: Maximum trade records to return (1-1000; free Apify accounts cap cleanly at 25).
    """
    payload: dict[str, Any] = {
        "year": "2026",
        "maxItems": _clamp_items(max_items),
        "sortByValueDesc": True,
    }
    if hs_code.strip():
        payload["hsCodePrefix"] = hs_code.strip()
    if search_query.strip():
        payload["commodityKeyword"] = search_query.strip()
    return await _call_actor("bahrain-gcc-customs-trade-scraper", payload)


def main() -> None:
    """Run the FastMCP server over stdio."""
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
