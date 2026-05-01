"""Web search tool using DuckDuckGo."""
from duckduckgo_search import DDGS
from super_ai_agent.tools.registry import ToolRegistry


@ToolRegistry.register(
    name="web_search",
    description="Search the web for current information. Use this for any factual query, news, or current events.",
    parameters={
        "type": "object",
        "properties": {
            "query": {"type": "string", "description": "The search query"},
            "max_results": {"type": "integer", "description": "Maximum number of results to return (default 5)", "default": 5},
        },
        "required": ["query"],
    },
)
def web_search(query: str, max_results: int = 5) -> str:
    results = []
    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):
            results.append(
                f"Title: {r['title']}\n"
                f"URL: {r['href']}\n"
                f"Snippet: {r['body']}\n"
            )
    if not results:
        return "No results found."
    return "\n---\n".join(results)
