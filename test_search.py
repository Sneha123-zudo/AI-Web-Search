from app.services.search_service import search_service


def main():

    results = search_service.search(
        "What is LangGraph?"
    )

    for result in results:
        print("TITLE:", result["title"])
        print("URL:", result["url"])
        print("SNIPPET:", result["snippet"])
        print("-" * 50)


if __name__ == "__main__":
    main()