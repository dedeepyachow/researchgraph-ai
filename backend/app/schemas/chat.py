from typing import Any

from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str


class QueryResponse(BaseModel):
    query: str
    answer: str
    context: list[dict[str, Any]]
