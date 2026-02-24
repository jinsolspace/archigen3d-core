from fastapi import APIRouter
from pydantic import BaseModel
from pathlib import Path

router = APIRouter()


class IndexRequest(BaseModel):
    folder_path: str


@router.post("/index")
async def index_folder(req: IndexRequest):
    """Index a folder of images and compute CLIP embeddings."""
    path = Path(req.folder_path)
    if not path.exists():
        return {"error": "Folder not found"}
    images = list(path.glob("**/*.jpg")) + list(path.glob("**/*.png")) + list(path.glob("**/*.webp"))
    return {"folder": str(path), "image_count": len(images), "status": "queued"}


@router.get("/images")
async def list_images():
    """List all indexed images."""
    return {"images": []}
