<!-- mcp-name: io.github.raghu-graph/kural-mcp -->

# Thirukkural MCP Server (`kural-mcp`)

A fast, offline-first `stdio` Model Context Protocol (MCP) server for the **Thirukkural**—all 1,330 classical Tamil couplets across 133 chapters (*Adhikarams*). Engineered for sub-millisecond local lookups, minimal token usage, O(1) theme-tag routing, and multi-scholar Tamil and English commentaries.

## Features

* **Zero Latency & 100% Offline:** Runs locally over `stdio` via `uvx` with the entire dataset bundled in memory—no external API keys, rate limits, or network hops.
* **Token-Lean by Design:** Returns compact JSON payloads (Tamil verse + concise English meaning) by default, fetching optional transliterations and scholar commentaries only when requested.
* **O(1) Theme-Tag Index:** Pre-computed chapter tags let agents look up verses by topic without scanning all 1,330 couplets.
* **Multi-Scholar Commentaries:** Includes Tamil *urai* from Mu. Varadarajan (`mu_varadarajan`), Solomon Pappaiah (`solomon_pappaiah`), and M. Karunanidhi (`kalaignar`), alongside English translations (`translation`, `couplet`).
* **Strict Pydantic Output Schemas:** Typed tool responses built on MCP Python SDK v2 (`MCPServer`).

---

## Quickstart (`uvx`)

### Claude Desktop / Cursor / VS Code / Windsurf

Add the following to your `mcp.json` configuration file:

```json
{
  "mcpServers": {
    "kural": {
      "transport": "stdio",
      "command": "uvx",
      "args": ["kural-mcp"]
    }
  }
}
```

### Claude Code

```bash
claude mcp add kural -- uvx kural-mcp
```

### LangChain / LangGraph / Deep Agents

```python
from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "kural": {
        "command": "uvx",
        "args": ["kural-mcp"],
        "transport": "stdio",
    }
})
tools = await client.get_tools()
```

---

## Exposed Tools

| Tool | Parameters | Description |
| :--- | :--- | :--- |
| **`list_tags`** | *None* | Returns a sorted list of all valid theme tags derived from the 133 chapters. |
| **`search_by_tag`** | `tag: str`, `limit: int = 3`, `include_transliteration: bool = False` | O(1) lookup of Thirukkural couplets matching a theme tag (e.g., `love`, `gratitude`, `truthfulness`). |
| **`get_kural`** | `number: int`, `scholar: str \| None = None`, `include_transliteration: bool = True` | Retrieves a specific Kural (`1`–`1330`) with optional scholar commentary. |
| **`search_keyword`** | `query: str`, `limit: int = 3`, `include_transliteration: bool = False` | Fallback full-text substring search across English meanings, chapter titles, transliterations, and Tamil text. |

---

## Using as an Agent Skill (`SKILL.md`)

If you use a skill-enabled agent harness (such as Claude Code, Codex CLI, or LangChain Deep Agents), you can install the bundled skill file (`skills/thirukkural/SKILL.md`) to guide your agent on when and how to invoke `kural-mcp` tools without fabricating Tamil text:

```bash
mkdir -p ~/.claude/skills/thirukkural
curl -fsSL https://raw.githubusercontent.com/raghu-graph/kural-mcp/main/skills/thirukkural/SKILL.md) -o ~/.claude/skills/thirukkural/SKILL.md
```

---

## Data Attribution & License

* **Server Code:** Released under the Apache-2.0 License.
* **Dataset:** Structured from the open-source [tk120404/thirukkural](https://github.com) dataset. Original Thirukkural couplets are in the public domain; included modern commentaries remain the intellectual property of their respective scholars/publishers.
