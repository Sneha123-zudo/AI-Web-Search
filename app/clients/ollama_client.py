import httpx

from app.core.config import settings


class OllamaClient:

    def __init__(self):
        self.base_url = settings.ollama_base_url
        self.model = settings.ollama_model
        self.timeout = settings.llm_timeout

    async def chat(self, messages: list[dict[str, str]]) -> str:

        payload = {
            "model": self.model,
            "messages": messages,
            "stream": False,
            "options": {
                "num_predict": settings.ollama_num_predict,
            },
        }

        async with httpx.AsyncClient(timeout=self.timeout) as client:

            try:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json=payload,
                )

                response.raise_for_status()

            # httpx timeouts carry an empty message, so state the
            # cause explicitly instead of letting it surface blank.
            except httpx.TimeoutException as exc:
                raise RuntimeError(
                    f"Ollama did not respond within {self.timeout}s "
                    f"(model={self.model}). The prompt may be too large "
                    f"or the model too slow for this machine."
                ) from exc

            except httpx.HTTPStatusError as exc:
                raise RuntimeError(
                    f"Ollama returned {exc.response.status_code} "
                    f"for model={self.model}: "
                    f"{exc.response.text[:200]}"
                ) from exc

            except httpx.RequestError as exc:
                raise RuntimeError(
                    f"Could not reach Ollama at {self.base_url}. "
                    f"Is it running? ({type(exc).__name__})"
                ) from exc

            data = response.json()

            return data["message"]["content"]


ollama_client = OllamaClient()