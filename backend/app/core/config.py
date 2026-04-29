import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

# backend/app/core/config.py -> core -> app -> backend -> project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]
BACKEND_DIR = PROJECT_ROOT / "backend"

# Allow this pattern:
# ENV_FILE=.env.dev uvicorn backend.app.main:app --reload
ENV_FILE = os.getenv("ENV_FILE")
if ENV_FILE:
    load_dotenv(PROJECT_ROOT / ENV_FILE)
else:
    load_dotenv(PROJECT_ROOT / ".env")


def _get_bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.lower() in {"1", "true", "yes", "y", "on"}


def _get_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or value == "":
        return default
    return int(value)


@dataclass(frozen=True)
class Settings:
    app_env: str = os.getenv("APP_ENV", "development")
    debug: bool = _get_bool("DEBUG", True)

    storage_dir: Path = Path(os.getenv("STORAGE_DIR", str(BACKEND_DIR / "data")))
    arxiv_api_url: str = os.getenv("ARXIV_API_URL", "http://export.arxiv.org/api/query")

    embedding_model: str = os.getenv(
        "EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2"
    )
    reranker_model: str = os.getenv(
        "RERANKER_MODEL", "cross-encoder/ms-marco-MiniLM-L-6-v2"
    )

    llm_provider: str = os.getenv("LLM_PROVIDER", "mock")
    llm_model_path: str | None = os.getenv("LLM_MODEL_PATH") or None

    retrieval_top_k: int = _get_int("RETRIEVAL_TOP_K", 10)
    rerank_top_k: int = _get_int("RERANK_TOP_K", 5)
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

    @property
    def raw_pdf_dir(self) -> Path:
        return self.storage_dir / "raw_pdfs"

    @property
    def extracted_image_dir(self) -> Path:
        return self.storage_dir / "extracted_images"

    @property
    def processed_dir(self) -> Path:
        return self.storage_dir / "processed"

    @property
    def index_dir(self) -> Path:
        return self.storage_dir / "indexes"

    def ensure_directories(self) -> None:
        for path in [
            self.storage_dir,
            self.raw_pdf_dir,
            self.extracted_image_dir,
            self.processed_dir,
            self.index_dir,
        ]:
            path.mkdir(parents=True, exist_ok=True)


settings = Settings()
settings.ensure_directories()
