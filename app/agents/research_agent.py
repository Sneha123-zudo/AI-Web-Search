import asyncio

from app.core.config import settings
from app.services.search_service import search_service
from app.services.scraper_service import scraper_service
from app.services.llm_service import llm_service


class ResearchAgent:

    def __init__(self):
        self.max_content_length = settings.max_content_length

    async def research(self, query: str) -> dict:
        """
        Research a user query using web search, webpage scraping,
        and the local LLM.
        """

        # Step 1: Search the web
        search_results = search_service.search(query)

        if not search_results:
            return {
                "answer": "No relevant search results were found.",
                "sources": [],
            }

        # Step 2: Scrape all search result URLs
        scrape_tasks = [
            self._scrape_source(result)
            for result in search_results
        ]

        scraped_results = await asyncio.gather(
            *scrape_tasks
        )

        # Step 3: Keep only successfully scraped sources
        valid_sources = [
            result
            for result in scraped_results
            if result is not None
        ]

        if not valid_sources:
            return {
                "answer": "Search results were found, but the webpages could not be read.",
                "sources": [
                    {
                        "title": result["title"],
                        "url": result["url"],
                    }
                    for result in search_results
                ],
            }

        # Step 4: Build context for the LLM
        research_context = self._build_context(valid_sources)

        # Step 5: Define instructions for the LLM
        system_prompt = """
You are an AI web research assistant.

Answer the user's question using only the web research context provided.

Rules:
- Use information from the provided sources.
- Do not invent facts that are not present in the context.
- Give a clear and well-structured answer.
- If the available information is insufficient, clearly say so.
- Do not claim that you searched sources that were not provided.
"""

        user_prompt = f"""
User Question:
{query}

Web Research Context:
{research_context}

Based on the research context above, provide the final answer.
"""

        # Step 6: Generate final answer
        answer = await llm_service.generate_response(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        # Step 7: Prepare sources
        sources = [
            {
                "title": source["title"],
                "url": source["url"],
            }
            for source in valid_sources
        ]

        return {
            "answer": answer,
            "sources": sources,
        }

    async def _scrape_source(self, result: dict) -> dict | None:
        """
        Scrape one search result.

        Returns None if scraping fails.
        """

        try:
            content = await scraper_service.scrape(
                result["url"]
            )

            if not content:
                return None

            # Prevent extremely large webpages from
            # overwhelming the local LLM.
            content = content[:self.max_content_length]

            return {
                "title": result["title"],
                "url": result["url"],
                "content": content,
            }

        except Exception as exc:
            print(
                f"Failed to scrape {result['url']}: {exc}"
            )

            return None

    def _build_context(self, sources: list[dict]) -> str:
        """
        Combine scraped sources into structured research context.
        """

        context_parts = []

        for index, source in enumerate(sources, start=1):

            source_context = f"""
SOURCE {index}

Title:
{source["title"]}

URL:
{source["url"]}

Content:
{source["content"]}
"""

            context_parts.append(source_context)

        return "\n\n".join(context_parts)


research_agent = ResearchAgent()