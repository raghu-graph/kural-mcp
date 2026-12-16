<!-- mcp-name: io.github.raghu-graph/kural-mcp -->

# kural-mcp

A fast, offline-first `stdio` MCP server for the **Thirukkural** (1,330 Tamil couplets across 133 chapters), featuring O(1) theme-tag lookups, keyword search, transliteration, and multi-scholar Tamil/English commentaries.

## Quickstart (`uvx`)

Add to Claude Desktop, Cursor, or VS Code `mcp.json`:

```json
{
  "mcpServers": {
    "kural": {
      "command": "uvx",
      "args": ["kural-mcp"]
    }
  }
}
```