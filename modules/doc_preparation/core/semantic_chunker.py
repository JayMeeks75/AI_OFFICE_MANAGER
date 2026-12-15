"""
Semantic Chunker
Groups sentences based on embedding similarity.
Prevents mid-thought splits.
Production-safe for RAG ingestion.
"""

from typing import List
import numpy as np
import re
from sentence_transformers import SentenceTransformer
from core.gpu_detect import detect_device
from core.logger import log_error


# ---------------------------
# Sentence Splitter
# ---------------------------

def split_into_sentences(text: str) -> List[str]:
    if not text:
        return []

    # Simple but stable sentence splitter
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


# ---------------------------
# Semantic Chunker Class
# ---------------------------

class SemanticChunker:

    def __init__(
        self,
        model_name: str = "all-MiniLM-L6-v2",
        similarity_threshold: float = 0.75,
        max_chunk_chars: int = 1200,
        min_chunk_chars: int = 200
    ):
        self.device = detect_device()
        self.model = SentenceTransformer(model_name, device=self.device)
        self.similarity_threshold = similarity_threshold
        self.max_chunk_chars = max_chunk_chars
        self.min_chunk_chars = min_chunk_chars

    # ---------------------------
    # Cosine Similarity
    # ---------------------------

    def _similarity(self, a: np.ndarray, b: np.ndarray) -> float:
        return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

    # ---------------------------
    # Main Chunk Function
    # ---------------------------

    def chunk(self, text: str) -> List[str]:
        try:
            sentences = split_into_sentences(text)

            if not sentences:
                return []

            if len(sentences) == 1:
                return sentences

            embeddings = self.model.encode(
                sentences,
                convert_to_numpy=True,
                normalize_embeddings=True
            )

            chunks = []
            current_chunk = sentences[0]
            current_embedding = embeddings[0]

            for i in range(1, len(sentences)):
                similarity = self._similarity(current_embedding, embeddings[i])

                # Decide whether to merge or split
                if (
                    similarity >= self.similarity_threshold and
                    len(current_chunk) + len(sentences[i]) < self.max_chunk_chars
                ):
                    current_chunk += " " + sentences[i]
                    current_embedding = (
                        current_embedding + embeddings[i]
                    ) / 2
                else:
                    if len(current_chunk) >= self.min_chunk_chars:
                        chunks.append(current_chunk.strip())
                    current_chunk = sentences[i]
                    current_embedding = embeddings[i]

            # Add final chunk
            if current_chunk:
                chunks.append(current_chunk.strip())

            return chunks

        except Exception as e:
            log_error(f"Semantic chunking failed: {e}")
            return []
