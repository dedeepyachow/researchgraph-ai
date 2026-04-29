from typing import Any

from pydantic import BaseModel


class IngestResult(BaseModel):
    source: str
    title: str
    summary: str
    sections: list[dict[str, Any]]
