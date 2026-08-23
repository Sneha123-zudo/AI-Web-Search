import asyncio

from app.agents.research_agent import research_agent


async def main():

    result = await research_agent.research(
        "What is LangGraph and how does it work?"
    )

    print("\nANSWER:\n")
    print(result["answer"])

    print("\nSOURCES:\n")

    for source in result["sources"]:
        print(source["title"])
        print(source["url"])
        print()


if __name__ == "__main__":
    asyncio.run(main())