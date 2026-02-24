"""Image generation using trained LoRA models."""
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class GenerateConfig:
    prompt: str = ""
    lora_path: str = ""
    negative_prompt: str = ""
    steps: int = 20
    guidance_scale: float = 7.5
    width: int = 512
    height: int = 512
    seed: int = -1


class ImageGenerator:
    def __init__(self):
        self._pipe = None

    def load_lora(self, lora_path: str):
        """Load a LoRA model for inference."""
        raise NotImplementedError("Generator coming soon")

    def generate(self, config: GenerateConfig):
        """Generate an image and return PIL Image."""
        raise NotImplementedError("Generator coming soon")
