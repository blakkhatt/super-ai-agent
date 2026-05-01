"""Web scraping tool."""
import requests
from bs4 import BeautifulSoup
from super_ai_agent.tools.registry import ToolRegistry


@ToolRegistry.register(
    name="web_scrape",
    description="Scrape and extract text content from a URL. Use to read articles, documentation, or any web page.",
    parameters={
        "type": "object",
        "properties": {
            "url": {"type": "string", "description": "The URL to scrape"},
            "max_length": {"type": "integer", "description": "Maximum characters to return", "default": 10000},
        },
        "required": ["url"],
    },
)
def web_scrape(url: str, max_length: int = 10000) -> str:
    try:
        resp = requests.get(url, timeout=15, headers={
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        })
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        text = "\n".join(lines)
        if len(text) > max_length:
            text = text[:max_length] + "\n...[truncated]"
        return text
    except requests.RequestException as e:
        return f"Error fetching URL: {e}"
    except Exception as e:
        return f"Error scraping page: {e}"
