"""LoRA training pipeline using diffusers + peft."""
from dataclasses import dataclass
from pathlib import Path


@dataclass
class LoRAConfig:
    model_name: str = "black-forest-labs/FLUX.1-dev"
    dataset_path: str = ""
    output_dir: str = "./output"
    output_name: str = "my_lora"
    steps: int = 1000
    learning_rate: float = 1e-4
    rank: int = 16
    batch_size: int = 1
    mixed_precision: str = "bf16"


class LoRATrainer:
    def __init__(self, config: LoRAConfig):
        self.config = config

    def train(self, progress_callback=None):
        """Run LoRA training. progress_callback(step, total, loss) called each step."""
        raise NotImplementedError("Training pipeline coming soon")

    def finetune(self, base_lora_path: str, additional_steps: int = 500, progress_callback=None):
        """Continue training from an existing LoRA checkpoint."""
        raise NotImplementedError("Fine-tuning pipeline coming soon")
