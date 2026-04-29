from functools import lru_cache

from backend.app.core.config import settings
from backend.app.services.embedding_service import EmbeddingModel
from backend.app.services.llm_service import LocalLLM
from backend.app.services.reranker_service import Reranker
from backend.app.stores.hybrid_index import HybridIndex


@lru_cache(maxsize=1)
def get_embedding_model() -> EmbeddingModel:
    return EmbeddingModel(model_name=settings.embedding_model)


@lru_cache(maxsize=1)
def get_index() -> HybridIndex:
    return HybridIndex(embedding_model=get_embedding_model())


@lru_cache(maxsize=1)
def get_reranker() -> Reranker:
    return Reranker(model_name=settings.reranker_model)


@lru_cache(maxsize=1)
def get_llm() -> LocalLLM:
    return LocalLLM(provider=settings.llm_provider, model_path=settings.llm_model_path)
