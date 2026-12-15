"""
Hierarchical Document Summarizer
Safe for large documents and RAG ingestion.
"""

from typing import List
from core.ollama_client import ask_ollama
from core.logger import log_error
from config import MAX_CONTEXT_CHARS


# --------------------------------------------------
# Prompt Builder
# --------------------------------------------------

def _build_summary_prompt(text: str) -> str:
    return f"""
You are a professional document summarizer.

Summarize the following text clearly and concisely.
Preserve key facts, names, obligations, numbers, and decisions.
Do not add new information.

Text:
{text}

Summary:
"""


# --------------------------------------------------
# Single-Pass Summary
# --------------------------------------------------

def summarize_text(text: str) -> str:
    if not text:
        return ""

    text = text[:MAX_CONTEXT_CHARS]

    try:
        prompt = _build_summary_prompt(text)
        return ask_ollama(prompt)
    except Exception as e:
        log_error(f"Summarization failed: {e}")
        return ""


# --------------------------------------------------
# Hierarchical Summarization
# --------------------------------------------------

def summarize_large_document(
    chunks: List[str],
    chunk_summary_limit: int = 1500
) -> str:
    """
    Summarizes a list of document chunks hierarchically.
    Prevents token overflow.
    """

    if not chunks:
        return ""

    try:
        # First-level summaries
        partial_summaries = []

        for chunk in chunks:
            if len(chunk) > chunk_summary_limit:
                chunk = chunk[:chunk_summary_limit]

            summary = summarize_text(chunk)
            if summary:
                partial_summaries.append(summary)

        # If small enough, combine directly
        combined = "\n\n".join(partial_summaries)

        if len(combined) < MAX_CONTEXT_CHARS:
            return summarize_text(combined)

        # Recursive reduction if still large
        reduced_chunks = [
            combined[i:i + chunk_summary_limit]
            for i in range(0, len(combined), chunk_summary_limit)
        ]

        return summarize_large_document(reduced_chunks)

    except Exception as e:
        log_error(f"Hierarchical summarization failed: {e}")
        return ""
