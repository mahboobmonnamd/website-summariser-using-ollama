import httpx
from bs4 import BeautifulSoup

def fetch_website_contents(url: str) -> str:
    try:
        response = httpx.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style"]):
            tag.decompose()

        return soup.get_text(separator=" ", strip=True)[:2_000]

    except Exception as e:
        raise RuntimeError(f"Failed to fetch {url}: {e}")

