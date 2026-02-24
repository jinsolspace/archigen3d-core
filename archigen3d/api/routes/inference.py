from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class GenerateRequest(BaseModel):
    prompt: str
    lora_path: str
    negative_prompt: str = ""
    steps: int = 20
    guidance_scale: float = 7.5
    width: int = 512
    height: int = 512
    seed: int = -1


@router.post("/generate")
async def generate(req: GenerateRequest):
    """Generate an image using a trained LoRA."""
    return {"status": "queued", "request": req.model_dump()}
