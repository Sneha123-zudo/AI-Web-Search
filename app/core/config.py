from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3:latest"

    # A local 8B model needs ~2 minutes for a full research answer,
    # so the LLM and the scraper cannot share one timeout.
    llm_timeout: int = 300
    scrape_timeout: int = 20

    # Caps generation length; at ~5 tok/s this is the main variable cost.
    ollama_num_predict: int = 400

    max_search_results: int = 3
    max_content_length: int = 2500

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()