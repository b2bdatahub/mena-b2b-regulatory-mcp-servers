# MENA & GCC B2B Regulatory & Commercial Data — Apify MCP Servers

Production-grade, **pure-HTTP (zero browser)** [Apify MCP Servers](https://apify.com/b2bdatahub) built by **[B2B Data Hub](https://b2bdatahub.pages.dev)** for **AI Agents (Claude Desktop, Cursor, n8n AI Agent)**, procurement teams, regulatory affairs (RA) officers, and GCC market intelligence pipelines.

- **Official Studio Hub:** https://b2bdatahub.pages.dev
- **Apify Store Profile:** https://apify.com/b2bdatahub
- **Turnkey n8n Pro Workflow Packs ($49):** https://b2bdatahub.gumroad.com

---

## Live Public MCP Actors (5/5 Verified)

| # | Registry / Data Source | Apify Actor Slug | Records | MCP Quick URL | n8n Pro Pack ($49) |
|---|------------------------|------------------|---------|---------------|--------------------|
| 1 | **Saudi SFDA Human Drugs Registry** (EN & العربية) | `b2bdatahub/saudi-sfda-drugs-registry-scraper` | 9,200+ | `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-drugs-registry-scraper` | [Get Pack](https://b2bdatahub.gumroad.com/l/ljomdg) |
| 2 | **Saudi SFDA Medical Devices (MDMA)** | `b2bdatahub/saudi-sfda-medical-devices-scraper` | 158,800+ | `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-medical-devices-scraper` | [Get Pack](https://b2bdatahub.gumroad.com/l/fyjva) |
| 3 | **Saudi SFDA Licensed Establishments & CR** | `b2bdatahub/saudi-sfda-licensed-establishments-scraper` | 28,100+ | `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-licensed-establishments-scraper` | [Get Pack](https://b2bdatahub.gumroad.com/l/gcgqkv) |
| 4 | **Saudi SFDA Cosmetics & Perfumes (eCosma)** | `b2bdatahub/saudi-sfda-cosmetics-registry-scraper` | 3.2M+ | `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-cosmetics-registry-scraper` | [Get Pack](https://b2bdatahub.gumroad.com/l/wszsn) |
| 5 | **Bahrain & GCC Customs HS-Code Imports** | `b2bdatahub/bahrain-gcc-customs-trade-scraper` | 870,000+ | `https://mcp.apify.com/?tools=actors,docs,b2bdatahub/bahrain-gcc-customs-trade-scraper` | [Get Pack](https://b2bdatahub.gumroad.com/l/bbkxej) |

> **Zero Personal PII:** All 5 Actors extract strictly official public government regulatory & commercial B2B records — no personal emails or phone numbers.

---

## Why These MCP Servers?
- **Pure-HTTP Python 3.12 (`128–512 MB` RAM):** Zero Chromium/Playwright bloat; fast sub-15s sync responses designed for MCP timeouts and n8n HTTP Request v4.2 nodes.
- **Transparent Pay-Per-Event (PPE) Pricing:** `$0.00` actor start. Tiered Store discounts starting at `$0.0035/record` (`$3.50/1K` Starter, `$2.50/1K` Business).
- **Free-Tier Graceful Exit:** Free Apify accounts extract up to **25 verified records per run** and exit cleanly (`exit_code=0`).

---

## Quick Start: Claude Desktop / Cursor MCP Config

Copy [`examples/claude_desktop_config.json`](./examples/claude_desktop_config.json) into your Claude Desktop (`claude_desktop_config.json`) or Cursor MCP settings:

```json
{
  "mcpServers": {
    "b2bdatahub-mena-mcp": {
      "command": "npx",
      "args": [
        "-y",
        "@apify/actors-mcp-server",
        "--actors",
        "b2bdatahub/saudi-sfda-drugs-registry-scraper,b2bdatahub/saudi-sfda-medical-devices-scraper,b2bdatahub/saudi-sfda-licensed-establishments-scraper,b2bdatahub/saudi-sfda-cosmetics-registry-scraper,b2bdatahub/bahrain-gcc-customs-trade-scraper"
      ],
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Hosted HTTP MCP (No Local Node.js Needed)
Connect directly using Apify's hosted MCP server:
```text
https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-drugs-registry-scraper,b2bdatahub/saudi-sfda-medical-devices-scraper,b2bdatahub/saudi-sfda-licensed-establishments-scraper,b2bdatahub/saudi-sfda-cosmetics-registry-scraper,b2bdatahub/bahrain-gcc-customs-trade-scraper
```

---

## Quick Start: Python REST / n8n Verification

Run [`examples/quick_test.py`](./examples/quick_test.py) to test live extraction (requires `APIFY_TOKEN` in your environment):

```bash
pip install httpx
export APIFY_TOKEN="apify_api_..."
python examples/quick_test.py
```

Example prompts you can give Claude / Cursor once connected:
- *"Find all SFDA-registered PARACETAMOL drugs with their SAR price, Saudi distributor, and manufacturer."*
- *"List 10 medical devices (MDMA) from SFDA and highlight any that are expired or expiring soon."*
- *"Look up SFDA-licensed cosmetic manufacturers in Mecca with their Saudi CR/700 number."*
- *"Search Bahrain Customs 2026 HS-code imports from India and summarize USD CIF value by commodity."*

---

## License
MIT — see [`LICENSE`](./LICENSE). Built & maintained by **[B2B Data Hub](https://b2bdatahub.pages.dev)**.
