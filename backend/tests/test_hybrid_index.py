from backend.app.stores.hybrid_index import HybridIndex


class FakeEmbeddingModel:
    def embed(self, texts: list[str]) -> list[list[float]]:
        vectors = []
        for text in texts:
            lower = text.lower()
            vectors.append([
                1.0 if "retrieval" in lower else 0.0,
                1.0 if "graph" in lower else 0.0,
                1.0 if "table" in lower else 0.0,
            ])
        return vectors


def test_hybrid_index_returns_relevant_result():
    index = HybridIndex(embedding_model=FakeEmbeddingModel())
    index.add_documents([
        {"id": "1", "heading": "Method", "content": "This paper uses retrieval augmented generation."},
        {"id": "2", "heading": "Graph", "content": "This paper builds a graph of citations."},
    ])

    results = index.search("retrieval method", top_k=1)
    assert len(results) == 1
    assert results[0]["id"] == "1"
