import numpy as np
from typing import List, Dict, Tuple
from sklearn.metrics.pairwise import cosine_similarity
from ..config import settings
from .standard_clauses import get_standard_clauses

class EmbeddingEngine:
    def __init__(self):
        self.use_mock = settings.use_mock_embeddings
        self.embedder = None
        if not self.use_mock:
            try:
                from sentence_transformers import SentenceTransformer
                self.embedder = SentenceTransformer('all-MiniLM-L6-v2')
                print("Loaded sentence-transformers for contract analysis")
            except Exception as e:
                print(f"Could not load embedder: {e}. Falling back to mock.")
                self.use_mock = True

        self.standard_clauses = get_standard_clauses()
        self.standard_texts = [c['text'] for c in self.standard_clauses]
        self.standard_embeddings = self._encode(self.standard_texts)

    def _encode(self, texts: List[str]) -> np.ndarray:
        if self.use_mock or self.embedder is None:
            rng = np.random.RandomState(42)
            return rng.rand(len(texts), 384)
        return self.embedder.encode(texts, convert_to_numpy=True)

    def compute_similarity(self, query: str) -> List[Tuple[int, float]]:
        query_emb = self._encode([query])[0]
        similarities = cosine_similarity(query_emb.reshape(1, -1), self.standard_embeddings).flatten()
        sorted_indices = np.argsort(similarities)[::-1]
        return [(idx, similarities[idx]) for idx in sorted_indices]
