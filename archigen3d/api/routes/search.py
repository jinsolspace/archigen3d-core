from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class SearchRequest(BaseModel):
    query: str
    limit: int = 20


@router.post("/query")
async def search_images(req: SearchRequest):
    """Search indexed images using natural language (CLIP)."""
    return {"query": req.query, "results": []}
