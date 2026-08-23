from app.clients.ollama_client import ollama_client


class LLMService:

    async def generate_response(
        self,
        system_prompt: str,
        user_prompt: str,
    ) -> str:

        messages = [
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ]

        response = await ollama_client.chat(messages)

        return response


llm_service = LLMService()