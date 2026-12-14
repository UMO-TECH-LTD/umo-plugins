"""Check the per-client MCP configuration without requiring a real API key."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "plugins/umo-knowledge"
name = "umo-knowledge"
url = "https://knowledge.umo.dev/mcp"
key = "UMO_KNOWLEDGE_MCP_KEY"


def read(path):
    return json.loads((root / path).read_text())


def check(host, server, auth):
    if server.get("url") != url or any(server.get(k) != v for k, v in auth.items()):
        raise SystemExit(f"{host}: unexpected UMO Knowledge endpoint or authentication")


# Claude also discovers root .mcp.json, even with an inline declaration.
if (root / ".mcp.json").exists():
    raise SystemExit("Claude: duplicate .mcp.json alongside the inline server")
claude = read(".claude-plugin/plugin.json")["mcpServers"][name]
check("Claude", claude, {"type": "http", "headers": {"Authorization": "Bearer ${" + key + "}"}})
cursor = read("mcp.json")["mcpServers"][name]
check("Cursor", cursor, {"headers": {"Authorization": "Bearer ${env:" + key + "}"}})
codex_file = read(".codex-plugin/plugin.json")["mcpServers"]
codex = read(codex_file)["mcpServers"][name]
check("Codex", codex, {"bearer_token_env_var": key})
if "headers" in codex or "http_headers" in codex:
    raise SystemExit("Codex: use the bearer environment variable only")
print("ok:   UMO Knowledge MCP configuration for Claude, Cursor and Codex")
