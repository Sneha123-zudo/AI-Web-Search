import asyncio

from app.services.scraper_service import scraper_service


async def main():
    url = "https://www.ibm.com/think/topics/langgraph"

    content = await scraper_service.scrape(url)

    print(content[:3000])


if __name__ == "__main__":
    asyncio.run(main())