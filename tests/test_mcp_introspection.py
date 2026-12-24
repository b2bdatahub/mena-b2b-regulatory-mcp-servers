"""Verify mena-b2b-mcp starts cleanly over stdio and lists all 5 tools WITHOUT APIFY_TOKEN."""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_TOOLS = {
    "search_saudi_sfda_drugs",
    "search_saudi_sfda_medical_devices",
    "search_saudi_sfda_facilities",
    "search_saudi_sfda_cosmetics",
    "search_bahrain_gcc_customs",
}


def run_introspection() -> None:
    env = dict(os.environ)
    env.pop("APIFY_TOKEN", None)
    env["PYTHONPATH"] = str(ROOT / "src") + os.pathsep + env.get("PYTHONPATH", "")

    proc = subprocess.Popen(
        [sys.executable, "-m", "mena_b2b_mcp.server"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    assert proc.stdin and proc.stdout and proc.stderr

    def send(msg: dict) -> None:
        proc.stdin.write(json.dumps(msg) + "\n")
        proc.stdin.flush()

    def recv() -> dict:
        line = proc.stdout.readline()
        if not line:
            err = proc.stderr.read()
            raise RuntimeError(f"Server closed stdout prematurely. stderr={err}")
        return json.loads(line)

    try:
        send(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {
                    "protocolVersion": "2024-11-05",
                    "capabilities": {},
                    "clientInfo": {"name": "glama-introspection-test", "version": "1.0.0"},
                },
            }
        )
        init_res = recv()
        assert "result" in init_res, f"Unexpected initialize response: {init_res}"

        send({"jsonrpc": "2.0", "method": "notifications/initialized"})
        send({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        tools_res = recv()
        assert "result" in tools_res, f"Unexpected tools/list response: {tools_res}"

        tools = tools_res["result"]["tools"]
        names = {t["name"] for t in tools}
        assert names == EXPECTED_TOOLS, f"Tool mismatch: got {names}, expected {EXPECTED_TOOLS}"
        for t in tools:
            schema = t.get("inputSchema") or {}
            assert schema.get("type") == "object", f"Invalid schema for {t['name']}: {schema}"
            assert t.get("description"), f"Missing description for {t['name']}"

        print(f"INTROSPECTION PASSED: {len(tools)}/5 tools listed with APIFY_TOKEN unset")
        for t in tools:
            props = list((t.get("inputSchema") or {}).get("properties", {}).keys())
            print(f"  - {t['name']}({', '.join(props)})")
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


if __name__ == "__main__":
    run_introspection()
