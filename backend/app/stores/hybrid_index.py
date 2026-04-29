from typing import Any, Protocol

import numpy as np
from rank_bm25 import BM25Okapi


class EmbeddingModelProtocol(Protocol):
    def embed(self, texts: list[str]) -> list[list[float]]:
        ...


class HybridIndex:
    """In-memory hybrid index.

    This is intentionally simple for the first repository version.
    Production upgrade path:
    - store metadata in PostgreSQL/SQLite
    - store vectors in Qdrant/FAISS/Chroma
    - persist BM25 index or rebuild it from stored chunks
    """

    def __init__(self, embedding_model: EmbeddingModelProtocol):
        self.embedding_model = embedding_model
        self.documents: list[dict[str, Any]] = []
        self.vectors: list[list[float]] | None = None
        self.bm25: BM25Okapi | None = None

    def add_documents(self, docs: list[dict[str, Any]]) -> None:
        clean_docs = [doc for doc in docs if doc.get("content", "").strip()]
        if not clean_docs:
            return

        self.documents.extend(clean_docs)
        contents = [doc["content"] for doc in self.documents]

        # Prototype behavior: rebuild all vectors and BM25 after every add.
        # Later, replace with incremental vector upsert into Qdrant/FAISS.
        self.vectors = self.embedding_model.embed(contents)
        self.bm25 = BM25Okapi([doc["content"].split() for doc in self.documents])

    def search(self, query: str, top_k: int = 10) -> list[dict[str, Any]]:
        if not self.documents or self.vectors is None or self.bm25 is None:
            return []

        query_vec = np.array(self.embedding_model.embed([query])[0], dtype=float)
        doc_vecs = np.array(self.vectors, dtype=float)
        dense_scores = np.dot(doc_vecs, query_vec)
        top_indices = np.argsort(dense_scores)[::-1][: top_k * 2]
        bm25_scores = self.bm25.get_scores(query.split())

        hybrid_scores: list[tuple[int, float]] = []
        for idx in top_indices:
            score = float(dense_scores[idx]) + 0.5 * float(bm25_scores[idx])
            hybrid_scores.append((int(idx), score))

        hybrid_scores.sort(key=lambda x: x[1], reverse=True)

        results: list[dict[str, Any]] = []
        for idx, score in hybrid_scores[:top_k]:
            item = dict(self.documents[idx])
            item["hybrid_score"] = float(score)
            results.append(item)
        return results

    def count(self) -> int:
        return len(self.documents)
