# MENA & GCC B2B Regulatory & Commercial Data — MCP Server

Production-grade **FastMCP stdio server** and **hosted remote Apify MCP endpoints** built by **[B2B Data Hub](https://b2bdatahub.pages.dev)** for **AI Agents (Claude Desktop, Cursor, Glama, n8n AI Agent)**, procurement teams, regulatory affairs (RA) officers, and GCC market intelligence pipelines.

- **Official Studio Hub:** https://b2bdatahub.pages.dev
- **Apify Store Profile:** https://apify.com/b2bdatahub
- **Turnkey n8n Pro Workflow Packs ($49):** https://b2bdatahub.gumroad.com

---

## Exposed MCP Tools (5/5 Verified Public Registries)

| Tool Name | Registry / Data Source | Apify Actor Slug | Coverage | n8n Pro Pack ($49) |
| --- | --- | --- | --- | --- |
| `search_saudi_sfda_drugs` | **Saudi SFDA Human Drugs Registry** (EN & العربية) | `b2bdatahub/saudi-sfda-drugs-registry-scraper` | 9,200+ | [Get Pack](https://b2bdatahub.gumroad.com/l/ljomdg) |
| `search_saudi_sfda_medical_devices` | **Saudi SFDA Medical Devices (MDMA)** | `b2bdatahub/saudi-sfda-medical-devices-scraper` | 158,800+ | [Get Pack](https://b2bdatahub.gumroad.com/l/fyjva) |
| `search_saudi_sfda_facilities` | **Saudi SFDA Licensed Establishments & CR** | `b2bdatahub/saudi-sfda-licensed-establishments-scraper` | 28,100+ | [Get Pack](https://b2bdatahub.gumroad.com/l/gcgqkv) |
| `search_saudi_sfda_cosmetics` | **Saudi SFDA Cosmetics & Perfumes (eCosma)** | `b2bdatahub/saudi-sfda-cosmetics-registry-scraper` | 3.2M+ | [Get Pack](https://b2bdatahub.gumroad.com/l/wszsn) |
| `search_bahrain_gcc_customs` | **Bahrain & GCC Customs HS-Code Imports** | `b2bdatahub/bahrain-gcc-customs-trade-scraper` | 870,000+ | [Get Pack](https://b2bdatahub.gumroad.com/l/bbkxej) |

> **Zero Personal PII:** All 5 tools return strictly official public government regulatory & commercial B2B records — no personal emails or phone numbers. Free Apify accounts extract up to **25 verified records per run**.

---

## Option 1: Run the Open-Source FastMCP Server Locally or via Docker

This repository ships a lightweight, installable Python 3.12 **FastMCP** stdio server (`src/mena_b2b_mcp/server.py` + `Dockerfile`) that starts cleanly and answers `initialize` / `tools/list` introspection with zero startup credentials. Set `APIFY_TOKEN` when invoking tools.

### Install via pip
```bash
pip install git+https://github.com/b2bdatahub/mena-b2b-regulatory-mcp-servers.git
APIFY_TOKEN=apify_api_... mena-b2b-mcp
```

### Build & Run with Docker
```bash
docker build -t mena-b2b-mcp .
docker run -i --rm -e APIFY_TOKEN=apify_api_... mena-b2b-mcp
```

### Claude Desktop / Cursor Config (Local Python)
```json
{
  "mcpServers": {
    "mena-b2b-mcp": {
      "command": "mena-b2b-mcp",
      "env": {
        "APIFY_TOKEN": "YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Run Introspection Test (no `APIFY_TOKEN` required)
```bash
python tests/test_mcp_introspection.py
```

---

## Option 2: Hosted Zero-Install Apify Remote MCP Endpoint

Connect directly via Apify's hosted MCP server or `@apify/actors-mcp-server` with zero Python/Docker setup:

```text
https://mcp.apify.com/?tools=actors,docs,b2bdatahub/saudi-sfda-drugs-registry-scraper,b2bdatahub/saudi-sfda-medical-devices-scraper,b2bdatahub/saudi-sfda-licensed-establishments-scraper,b2bdatahub/saudi-sfda-cosmetics-registry-scraper,b2bdatahub/bahrain-gcc-customs-trade-scraper
```

Or copy [`examples/claude_desktop_config.json`](./examples/claude_desktop_config.json):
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

---

## Quick Python REST Smoke Test

```bash
pip install httpx
export APIFY_TOKEN="apify_api_..."
python examples/quick_test.py
```

## License
MIT — see [`LICENSE`](./LICENSE). Built & maintained by **[B2B Data Hub](https://b2bdatahub.pages.dev)**.
