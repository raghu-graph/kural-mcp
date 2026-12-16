import json
from importlib import resources
from pydantic import BaseModel, Field
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Thirukkural", version="0.1.1", description="A Thirukkural MCP with search and retrieval tools.")


# 1. Pydantic Output Schemas
class KuralEntry(BaseModel):
    kural: int = Field(description="Kural number (1-1330)")
    chapter: str = Field(description="Chapter number and name in English and Tamil")
    kural_ta: list[str] = Field(description="Two-line Tamil verse")
    meaning: str = Field(description="Concise English meaning")
    transliteration: list[str] | None = Field(default=None, description="Optional English transliteration")
    commentary: dict[str, str] | None = Field(default=None, description="Optional scholar commentary")


class KuralSearchResponse(BaseModel):
    query: str
    count: int
    results: list[KuralEntry]
    note: str | None = None


# 2. Load Static Dataset into Memory Once
def _load_data() -> dict:
    with resources.files("kural_mcp").joinpath("data.json").open("r", encoding="utf-8") as f:
        return json.load(f)


DATA = _load_data()
KURALS: dict = DATA["kurals"]
TAG_INDEX: dict[str, list[int]] = DATA["tag_index"]


def _to_kural_entry(
    num: int,
    item: dict,
    scholar: str | None = None,
    include_transliteration: bool = False,
) -> KuralEntry:
    commentary = None
    if scholar:
        ta_comm = item["commentaries"]["ta"].get(scholar)
        en_comm = item["commentaries"]["en"].get(scholar)
        if ta_comm or en_comm:
            commentary = {scholar: ta_comm or en_comm}

    return KuralEntry(
        kural=num,
        chapter=f"{item['chapter_no']}. {item['adhikaram']['en']} ({item['adhikaram']['ta']})",
        kural_ta=item["kural_ta"],
        meaning=item["meaning_en_concise"],
        transliteration=item["transliteration"] if include_transliteration else None,
        commentary=commentary,
    )


# 3. Four Universal MCP Tools (No Resources Required)
@mcp.tool()
def list_tags() -> list[str]:
    """List all valid theme tags available for search_by_tag."""
    return sorted(TAG_INDEX.keys())


@mcp.tool()
def search_by_tag(tag: str, limit: int = 3, include_transliteration: bool = False) -> KuralSearchResponse:
    """Find Thirukkural couplets matching a theme tag (call list_tags first if unsure of exact tag names)."""
    clean_tag = tag.lower().strip()
    ids = TAG_INDEX.get(clean_tag, [])
    if not ids:
        partial = [t for t in TAG_INDEX if clean_tag in t][:5]
        hint = f"Did you mean: {', '.join(partial)}?" if partial else "Call list_tags() to see all valid tags."
        return KuralSearchResponse(query=tag, count=0, results=[], note=f"Tag not found. {hint}")

    entries = [
        _to_kural_entry(n, KURALS[str(n)], include_transliteration=include_transliteration)
        for n in ids[:limit]
    ]
    return KuralSearchResponse(query=tag, count=len(entries), results=entries)


@mcp.tool()
def get_kural(number: int, scholar: str | None = None, include_transliteration: bool = True) -> KuralEntry:
    """Retrieve a specific Thirukkural by number (1-1330). Optional scholar: 'mu_varadarajan', 'solomon_pappaiah', 'kalaignar', 'translation', 'couplet'."""
    item = KURALS.get(str(number))
    if not item:
        raise ValueError("Kural number must be between 1 and 1330.")
    return _to_kural_entry(number, item, scholar=scholar, include_transliteration=include_transliteration)


@mcp.tool()
def search_keyword(query: str, limit: int = 3, include_transliteration: bool = False) -> KuralSearchResponse:
    """Fallback full-text search across English meanings, chapter titles, transliterations, and Tamil verses."""
    q = query.lower().strip()
    if not q:
        return KuralSearchResponse(query=query, count=0, results=[], note="Please provide a non-empty keyword.")

    matches: list[KuralEntry] = []
    for num_str, item in KURALS.items():
        haystack = " ".join([
            item["meaning_en_concise"],
            item["adhikaram"]["en"],
            " ".join(item["transliteration"]),
            " ".join(item["kural_ta"]),
        ]).lower()
        if q in haystack:
            matches.append(_to_kural_entry(int(num_str), item, include_transliteration=include_transliteration))
            if len(matches) >= limit:
                break

    note = None if matches else f"No kurals matched '{query}'. Try list_tags() to browse by theme."
    return KuralSearchResponse(query=query, count=len(matches), results=matches, note=note)


def main():
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()