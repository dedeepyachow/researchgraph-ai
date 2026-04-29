from fastapi import APIRouter

from backend.app.core.config import settings
from backend.app.core.dependencies import get_index, get_reranker
from backend.app.schemas.search import SearchResult

router = APIRouter()


@router.get("/search", response_model=SearchResult)
def search(q: str) -> dict:
    candidates = get_index().search(q, top_k=settings.retrieval_top_k)
    reranked = get_reranker().rerank(q, candidates, top_k=settings.rerank_top_k)
    return {"query": q, "results": reranked}
