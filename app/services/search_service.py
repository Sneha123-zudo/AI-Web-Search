from ddgs import DDGS

from app.core.config import settings


class SearchService:

    def search(self, query: str) -> list[dict[str, str]]:
        results = DDGS().text(
            query,
            max_results=settings.max_search_results,
        )

        search_results = []

        for result in results:
            search_results.append(
                {
                    "title": result.get("title", ""),
                    "url": result.get("href", ""),
                    "snippet": result.get("body", ""),
                }
            )

        return search_results


search_service = SearchService()

