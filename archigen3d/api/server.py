from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import training, inference, search, library
import uvicorn

app = FastAPI(title="Archigen3D Core", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(library.router, prefix="/library", tags=["library"])
app.include_router(training.router, prefix="/training", tags=["training"])
app.include_router(inference.router, prefix="/inference", tags=["inference"])
app.include_router(search.router, prefix="/search", tags=["search"])


@app.get("/health")
async def health():
    return {"status": "ok", "version": "0.1.0"}


def main():
    uvicorn.run("archigen3d.api.server:app", host="127.0.0.1", port=8765, reload=False)


if __name__ == "__main__":
    main()
