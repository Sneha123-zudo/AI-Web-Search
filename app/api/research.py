import traceback

from fastapi import APIRouter, HTTPException

from app.agents.research_agent import research_agent
from app.schemas.request import ResearchRequest
from app.schemas.response import ResearchResponse


router = APIRouter(
    prefix="/research",
    tags=["Research"],
)


@router.post(
    "",
    response_model=ResearchResponse,
)
async def research(
    request: ResearchRequest,
) -> ResearchResponse:

    try:
        result = await research_agent.research(
            request.query
        )

        return ResearchResponse(**result)

    # Never re-wrap a deliberate HTTP error as a 500.
    except HTTPException:
        raise

    # Raised by OllamaClient with an actionable message.
    except RuntimeError as exc:
        traceback.print_exc()

        raise HTTPException(
            status_code=504,
            detail=f"Research failed: {exc}",
        )

    except Exception as exc:
        traceback.print_exc()

        # Include the type name: some exceptions (notably httpx
        # timeouts) stringify to an empty message.
        detail = f"{type(exc).__name__}: {exc}" if str(exc) else type(exc).__name__

        raise HTTPException(
            status_code=500,
            detail=f"Research failed: {detail}",
        )