from typing import Sequence

import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.preprocessing import normalize


class EmbeddingModel:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model_name = model_name
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        if not texts:
            return []
        embeddings = self.model.encode(list(texts), convert_to_numpy=True, show_progress_bar=False)
        embeddings = normalize(np.asarray(embeddings), axis=1)
        return embeddings.tolist()
