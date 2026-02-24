from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class TrainingConfig(BaseModel):
    model_name: str = "black-forest-labs/FLUX.1-dev"
    dataset_path: str
    output_name: str
    steps: int = 1000
    learning_rate: float = 1e-4
    rank: int = 16
    batch_size: int = 1


class FinetuneConfig(BaseModel):
    base_lora: str
    dataset_path: str
    additional_steps: int = 500


@router.post("/start")
async def start_training(config: TrainingConfig):
    """Start a new LoRA training run."""
    return {"job_id": "placeholder", "status": "queued", "config": config.model_dump()}


@router.post("/finetune")
async def finetune(config: FinetuneConfig):
    """Fine-tune an existing LoRA with more images."""
    return {"job_id": "placeholder", "status": "queued", "config": config.model_dump()}


@router.get("/status/{job_id}")
async def training_status(job_id: str):
    """Get training job status and progress."""
    return {"job_id": job_id, "status": "unknown", "progress": 0, "loss": None}


@router.get("/models")
async def list_models():
    """List all trained LoRA models."""
    return {"models": []}
