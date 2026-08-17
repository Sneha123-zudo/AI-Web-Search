import uvicorn

from fastapi import FastAPI

from app.api.research import router as research_router


app = FastAPI(
    title="AI Web Research Assistant",
    description="AI-powered web research assistant using web search, scraping, and Ollama.",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "AI Web Research Assistant is running."
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }


app.include_router(research_router)


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )