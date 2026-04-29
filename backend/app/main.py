from fastapi import FastAPI

from backend.app.api import chat, health, ingest, search
from backend.app.core.logging import configure_logging

configure_logging()

app = FastAPI(
    title="ResearchGraph AI",
    description="Multimodal research copilot with arXiv ingestion, PDF parsing, hybrid retrieval, reranking, and local LLM generation.",
    version="0.1.0",
)

app.include_router(health.router, tags=["Health"])
app.include_router(ingest.router, prefix="/ingest", tags=["Ingestion"])
app.include_router(search.router, tags=["Search"])
app.include_router(chat.router, tags=["Chat"])
