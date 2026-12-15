import os
import pickle
import numpy as np
from rank_bm25 import BM25Okapi
from core.vector_manager import collection, model
from config import VECTOR_DB_PATH

BM25_PATH = os.path.join("DOC_RAG_SYSTEM", "search", "bm25_store.pkl")


class HybridSearchEngine:
    def __init__(self):
        self.documents = []
        self.bm25 = None
        self._load_or_build_bm25()

    # ---------------------------
    # Build BM25 from Chroma DB
    # ---------------------------
    def _load_or_build_bm25(self):
        if os.path.exists(BM25_PATH):
            with open(BM25_PATH, "rb") as f:
                self.documents, self.bm25 = pickle.load(f)
        else:
            self._rebuild_bm25()

    def _rebuild_bm25(self):
        results = collection.get(include=["documents"])
        self.documents = results["documents"]

        tokenized = [doc.split() for doc in self.documents]
        self.bm25 = BM25Okapi(tokenized)

        with open(BM25_PATH, "wb") as f:
            pickle.dump((self.documents, self.bm25), f)

    # ---------------------------
    # Hybrid Search
    # ---------------------------
    def search(self, query, k=5):
        # Vector search first
        vector_results = collection.query(
            query_embeddings=model.encode([query]).tolist(),
            n_results=20
        )

        vector_docs = vector_results["documents"][0]
        vector_scores = vector_results["distances"][0]

        # BM25 scores
        bm25_scores = self.bm25.get_scores(query.split())

        # Normalize both
        norm_vector = self._normalize(np.array(vector_scores))
        norm_bm25 = self._normalize(np.array(bm25_scores))

        # Combine scores
        combined_scores = {}

        for doc, score in zip(vector_docs, norm_vector):
            combined_scores[doc] = score

        for doc, score in zip(self.documents, norm_bm25):
            if doc in combined_scores:
                combined_scores[doc] += score * 0.7  # keyword weight
            else:
                combined_scores[doc] = score * 0.7

        # Sort by combined score
        ranked = sorted(combined_scores.items(), key=lambda x: x[1], reverse=True)

        return [doc for doc, _ in ranked[:k]]

    def _normalize(self, arr):
        if len(arr) == 0:
            return arr
        min_v = arr.min()
        max_v = arr.max()
        if max_v - min_v == 0:
            return arr
        return (arr - min_v) / (max_v - min_v)
