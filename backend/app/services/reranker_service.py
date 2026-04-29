from typing import Any

from sentence_transformers import CrossEncoder


class Reranker:
    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"):
        self.model_name = model_name
        self.model = CrossEncoder(model_name)

    def rerank(self, query: str, candidates: list[dict[str, Any]], top_k: int = 5) -> list[dict[str, Any]]:
        if not candidates:
            return []

        texts = [
            f"Query: {query} Document: {item.get('heading', '')} {item.get('content', '')}"
            for item in candidates
        ]
        scores = self.model.predict(texts)
        ranked = sorted(zip(candidates, scores), key=lambda x: x[1], reverse=True)

        output: list[dict[str, Any]] = []
        for item, score in ranked[:top_k]:
            enriched = dict(item)
            enriched["rerank_score"] = float(score)
            output.append(enriched)
        return output
