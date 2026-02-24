"""CLIP-based semantic image search."""
from pathlib import Path
from typing import List, Tuple


class CLIPSearchEngine:
    def __init__(self, model_name: str = "ViT-B-32"):
        self._model = None
        self._preprocess = None
        self._index: dict = {}  # path -> embedding

    def index_image(self, image_path: str) -> bool:
        """Compute and store CLIP embedding for an image."""
        raise NotImplementedError("CLIP indexing coming soon")

    def index_folder(self, folder_path: str, progress_callback=None) -> int:
        """Index all images in a folder. Returns count indexed."""
        path = Path(folder_path)
        images = list(path.glob("**/*.jpg")) + list(path.glob("**/*.png"))
        for i, img in enumerate(images):
            self.index_image(str(img))
            if progress_callback:
                progress_callback(i + 1, len(images))
        return len(images)

    def search(self, query: str, top_k: int = 20) -> List[Tuple[str, float]]:
        """Search images by text query. Returns [(path, score)]."""
        raise NotImplementedError("CLIP search coming soon")
