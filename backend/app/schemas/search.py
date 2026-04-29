from typing import Any

from pydantic import BaseModel


class SearchResult(BaseModel):
    query: str
    results: list[dict[str, Any]]
