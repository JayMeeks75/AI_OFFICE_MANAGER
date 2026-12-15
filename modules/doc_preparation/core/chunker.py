"""
Chunker Module
Handles safe and production-ready document chunking.
Supports overlap and optional sentence-aware splitting.
"""

import re
from typing import List


def normalize_text(text: str) -> str:
    """
    Normalize whitespace and remove excessive newlines.
    """
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 100,
    sentence_aware: bool = False
) -> List[str]:
    """
    Splits text into chunks with overlap.

    Args:
        text: Raw text string.
        chunk_size: Max characters per chunk.
        overlap: Overlap characters between chunks.
        sentence_aware: Try to split at sentence boundaries.

    Returns:
        List of text chunks.
    """

    if not text or not isinstance(text, str):
        return []

    text = normalize_text(text)

    if len(text) <= chunk_size:
        return [text]

    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size

        if sentence_aware and end < text_length:
            # Try to break at last sentence boundary
            sentence_end = text.rfind(".", start, end)
            if sentence_end != -1 and sentence_end > start:
                end = sentence_end + 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def chunk_by_paragraph(
    text: str,
    max_chunk_size: int = 1000
) -> List[str]:
    """
    Alternative chunking method: splits by paragraphs first.
    """

    if not text:
        return []

    paragraphs = [p.strip() for p in text.split("\n") if p.strip()]

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:
        if len(current_chunk) + len(paragraph) < max_chunk_size:
            current_chunk += paragraph + "\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())
            current_chunk = paragraph + "\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks
