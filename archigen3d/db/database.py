"""SQLite database for storing image metadata and embeddings."""
import aiosqlite
from pathlib import Path

DB_PATH = Path.home() / ".archigen3d" / "data.db"

CREATE_TABLES = """
CREATE TABLE IF NOT EXISTS images (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT UNIQUE NOT NULL,
    indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    width INTEGER,
    height INTEGER
);

CREATE TABLE IF NOT EXISTS embeddings (
    image_id INTEGER PRIMARY KEY REFERENCES images(id),
    embedding BLOB NOT NULL
);

CREATE TABLE IF NOT EXISTS models (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL,
    path TEXT NOT NULL,
    base_model TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    steps INTEGER,
    metadata TEXT
);

CREATE TABLE IF NOT EXISTS training_jobs (
    id TEXT PRIMARY KEY,
    status TEXT DEFAULT 'queued',
    config TEXT,
    progress INTEGER DEFAULT 0,
    loss REAL,
    started_at TIMESTAMP,
    finished_at TIMESTAMP
);
"""


async def get_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = await aiosqlite.connect(DB_PATH)
    await db.executescript(CREATE_TABLES)
    return db
