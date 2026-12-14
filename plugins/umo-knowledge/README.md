# umo-knowledge

MCP-only plugin for UMO Knowledge, the map of UMO services, APIs and documents. It adds one
read-only MCP server and nothing else: no hooks, no skills, no rules.

| | |
|---|---|
| Server name | `umo-knowledge` |
| URL | `https://knowledge.umo.dev/mcp` |
| Network | Company VPN. `knowledge.umo.dev` has no public route |
| Auth | `Authorization: Bearer $UMO_KNOWLEDGE_MCP_KEY` (a control-auth `dak_` API key) |

The MCP client runs on your machine, so the VPN on your machine is enough. This
is why the plugin works in Claude Code and the Claude desktop app, and why a
claude.ai web connector does not: that one calls from Anthropic's cloud.

## Requirements

1. Connect to the company VPN.
2. Get your own API key from control-auth. Do not share one key across people.
3. Export it where your agent host can see it:

   ```bash
   export UMO_KNOWLEDGE_MCP_KEY="<your key>"
   ```

   On macOS put the line in `~/.zshenv` so apps started from the Dock see it,
   then restart the app.

## Install

### Claude Code and Claude desktop

```bash
claude plugin marketplace add <org>/<repo>
claude plugin install umo-knowledge@umo-plugins
```

On a Claude Team plan an Owner can add the plugin to the organization library,
and each member installs it from there. The key and the VPN stay per person.

### Cursor

Settings → Plugins, add this marketplace, install `umo-knowledge`, reload the
window, then enable `umo-knowledge` under MCP.

### Codex

Point Codex at `plugins/umo-knowledge/` and install from the Codex UI.

## Verify

Ask the agent to call `knowledge_status`. Check `data.server.name` for
`umo-knowledge` and note the version. The server keeps key identifiers out of results.

- The private `platform` profile reports backend health in `data.backends`.
- If `data.scope` is `published_documents`, check `data.document_count`.
  This collection only includes documents that the operator approved.

| Symptom | Cause |
|---|---|
| Could not resolve host / timeout | VPN is off |
| 401 | Key missing, not exported to the app, or revoked |

## Tools

The table covers the private Platform profile. The published collection offers
search, get, list, related, status and types. It excludes gaps, drift and findings.
If a tool is absent, check the profile before you interpret the result.

| Tool | Job |
|---|---|
| `knowledge_search` | Find services, APIs, data stores and documents by keyword |
| `knowledge_get` | Read one item by its ref |
| `knowledge_list` | List items of one type, with filters |
| `knowledge_related` | Links between documents |
| `knowledge_gaps` | Missing or stale coverage |
| `knowledge_drift` | Where the landscape differs from the code |
| `knowledge_findings` | Governance findings with a suggested fix |
| `knowledge_status` | Server version and profile-specific status |
| `knowledge_types` | Which kinds of item exist, and the filters each takes |

Every result carries its `sources`, its `coverage` and any `gaps`.

The server runs as the `arch-repo-mcp` service in the `david`
repo. This plugin holds only the client config.

## Manifests

| Host | File |
|------|------|
| Claude | `.claude-plugin/plugin.json` (MCP inline) |
| Cursor | `.cursor-plugin/plugin.json` + `mcp.json` |
| Codex | `.codex-plugin/plugin.json` + `codex.mcp.json` |
