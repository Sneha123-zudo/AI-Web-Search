import httpx
from bs4 import BeautifulSoup

from app.core.config import settings


class ScraperService:

    async def scrape(self, url: str) -> str:
        """
        Fetch a webpage and extract clean readable text.
        """

        headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0 Safari/537.36"
            )
        }

        async with httpx.AsyncClient(
            timeout=settings.scrape_timeout,
            follow_redirects=True,
        ) as client:

            response = await client.get(
                url,
                headers=headers,
            )

            response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "html.parser",
        )

        # Remove unwanted webpage elements
        for tag in soup(
            [
                "script",
                "style",
                "nav",
                "header",
                "footer",
                "noscript",
            ]
        ):
            tag.decompose()

        # Extract text from HTML
        text = soup.get_text(
            separator=" ",
            strip=True,
        )

        # Remove excessive spaces/newlines
        clean_text = " ".join(text.split())

        return clean_text


scraper_service = ScraperService()