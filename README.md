# Archigen3D Core

Python backend for Archigen3D — handles LoRA training, image generation, and CLIP-based semantic search.

## Stack
- FastAPI (REST API, runs locally on port 8765)
- diffusers + peft (LoRA training)
- open-clip-torch (semantic image search)
- SQLite + aiosqlite (local storage)
- Supports NVIDIA CUDA + Apple Silicon MPS

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -e ".[dev]"
```

## Run

```bash
archigen3d
# or
uvicorn archigen3d.api.server:app --host 127.0.0.1 --port 8765
```

## API

| Method | Path | Description |
|--------|------|-------------|
| GET | /health | Health check |
| POST | /library/index | Index a folder of images |
| GET | /library/images | List indexed images |
| POST | /training/start | Start LoRA training |
| POST | /training/finetune | Fine-tune existing LoRA |
| GET | /training/status/{id} | Get training progress |
| GET | /training/models | List trained models |
| POST | /inference/generate | Generate an image |
| POST | /search/query | Text-to-image search |

## Architecture

```
archigen3d/
├── api/           # FastAPI routes
├── training/      # LoRA training (diffusers + peft)
├── inference/     # Image generation
├── search/        # CLIP semantic search
└── db/            # SQLite storage
```
