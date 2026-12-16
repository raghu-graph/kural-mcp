---
name: thirukkural
description: Look up, search, and cite relevant Thirukkural couplets (1,330 Tamil verses across 133 chapters) with concise English meanings, transliterations, and scholar commentaries via the kural-mcp server. Use when the user asks for quotes, ethical guidance, leadership wisdom, or specific Thirukkural verses.
---

# Thirukkural Wisdom & Lookup Skill

Use the `kural-mcp` tools to retrieve accurate, verbatim Thirukkural couplets without guessing or fabricating Tamil text.

## Available Tools
- `list_tags()`: Returns all valid theme tags derived from the 133 *Adhikarams* (chapters).
- `search_by_tag(tag, limit=3, include_transliteration=False)`: Fast O(1) lookup of couplets matching a theme tag.
- `get_kural(number, scholar=None, include_transliteration=True)`: Fetch a specific Kural (`1`–`1330`). Optional `scholar` values: `mu_varadarajan`, `solomon_pappaiah`, `kalaignar`, `translation`, `couplet`.
- `search_keyword(query, limit=3, include_transliteration=False)`: Fallback substring search across English meanings, chapter titles, transliterations, and Tamil verses.

## Execution Workflow
1. **By Modern Theme or Advice:**
   - Call `list_tags()` first if you are unsure of exact tag names.
   - Call `search_by_tag(tag="<matched_tag>", limit=2)` to keep context lean.
   - If no tag fits, fall back to `search_keyword(query="<core_keyword>", limit=2)`.
2. **By Specific Kural Number:**
   - Call `get_kural(number=<1-1330>)`. Pass `scholar="mu_varadarajan"` (or another requested scholar) only when the user asks for detailed commentary.
3. **Output Formatting:**
   - Always present the **Kural number and Chapter (*Adhikaram*)**, the **two-line Tamil verse (`kural_ta`)**, and the **concise English meaning (`meaning`)**.
   - Never alter or paraphrase the Tamil lines returned by the tool.
