"""
Deduplicator Module
Removes exact and near-duplicate chunks safely.
"""

import hashlib
from typing import List


class ChunkDeduplicator:
    def __init__(self, similarity_threshold: float = 0.95):
        self.similarity_threshold = similarity_threshold

    # ---------------------------
    # Exact hash deduplication
    # ---------------------------
    def _hash(self, text: str) -> str:
        return hashlib.sha256(text.encode("utf-8")).hexdigest()

    # ---------------------------
    # Basic similarity check
    # ---------------------------
    def _similar(self, a: str, b: str) -> float:
        set_a = set(a.split())
        set_b = set(b.split())

        if not set_a or not set_b:
            return 0.0

        overlap = len(set_a.intersection(set_b))
        union = len(set_a.union(set_b))

        return overlap / union

    # ---------------------------
    # Public method
    # ---------------------------
    def deduplicate(self, chunks: List[str]) -> List[str]:
        if not chunks:
            return []

        unique_chunks = []
        seen_hashes = set()

        for chunk in chunks:
            chunk = chunk.strip()
            if not chunk:
                continue

            h = self._hash(chunk)

            # Exact duplicate
            if h in seen_hashes:
                continue

            # Near-duplicate check
            is_duplicate = False
            for existing in unique_chunks:
                if self._similar(chunk, existing) >= self.similarity_threshold:
                    is_duplicate = True
                    break

            if not is_duplicate:
                unique_chunks.append(chunk)
                seen_hashes.add(h)

        return unique_chunks

