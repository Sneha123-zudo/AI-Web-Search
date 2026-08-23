import asyncio

from app.clients.ollama_client import ollama_client


async def main():
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": "Explain web scraping in one sentence."
        }
    ]

    response = await ollama_client.chat(messages)

    print(response)


if __name__ == "__main__":
    asyncio.run(main())