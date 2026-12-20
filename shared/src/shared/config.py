import os
from pathlib import Path

from dotenv import load_dotenv


def find_repo_root(start: Path | None = None) -> Path:
    current = (start or Path(__file__)).resolve()
    for candidate in (current, *current.parents):
        if (candidate / ".env.example").is_file() and (candidate / "tracks").is_dir():
            return candidate
    raise FileNotFoundError("Could not locate repo root; expected .env.example and tracks/")


REPO_ROOT = find_repo_root()
load_dotenv(REPO_ROOT / ".env")


def require_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(
            f"Environment variable {name} is not set. "
            "Copy .env.example to .env and fill it in."
        )
    return value
