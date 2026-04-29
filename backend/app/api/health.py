from fastapi import APIRouter

from backend.app.core.config import settings

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "app_env": settings.app_env,
        "llm_provider": settings.llm_provider,
        "llm_model_path": settings.llm_model_path,
    }
