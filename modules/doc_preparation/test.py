"""
End-to-End System Test
Tests ingestion + persistent chroma + hybrid search + ollama answer
"""

import os
import shutil
import time

from core.vector_manager import count
from core.vector_manager import reset
from search.hybrid_engine import HybridSearchEngine
from core.ollama_client import ask_ollama, ollama_available
from core.normalizer import normalize_text
from core.cleaner import clean_text
from core.chunker import chunk_text
from core.vector_manager import add_documents


TEST_DOC_TEXT = """
Test Document

The capital of France is Paris.
Paris is known for the Eiffel Tower.
The currency of France is the Euro.
"""


def create_test_document():
    os.makedirs("INBOX", exist_ok=True)
    path = os.path.join("INBOX", "test_doc.txt")

    with open(path, "w", encoding="utf-8") as f:
        f.write(TEST_DOC_TEXT)

    return path


def ingest_test_document(path):
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()

    normalized = normalize_text(raw)
    cleaned = clean_text(normalized)
    chunks = chunk_text(cleaned)

    add_documents(chunks)

    # Remove file after ingestion
    os.remove(path)


def test_vector_count():
    doc_count = count()
    print(f"Vector count: {doc_count}")
    assert doc_count > 0, "Vector DB is empty."


def test_hybrid_search():
    engine = HybridSearchEngine()
    results = engine.search("What is the capital of France?", k=3)

    print("Hybrid search results:")
    for r in results:
        print("-", r)

    assert any("Paris" in r for r in results), "Hybrid search failed."


def test_ollama_answer():
    if not ollama_available():
        raise RuntimeError("Ollama is not running.")

    engine = HybridSearchEngine()
    docs = engine.search("What is the capital of France?", k=3)

    context = "\n\n".join(docs)

    prompt = f"""
Answer using ONLY the context.

Context:
{context}

Question:
What is the capital of France?

Answer:
"""

    response = ask_ollama(prompt)

    print("\nLLM Response:")
    print(response)

    assert "Paris" in response, "Ollama response incorrect."


def run_full_test():
    print("\n--- RESETTING VECTOR DB ---")
    reset()

    print("\n--- CREATING TEST DOCUMENT ---")
    path = create_test_document()

    print("\n--- INGESTING ---")
    ingest_test_document(path)

    print("\n--- VERIFY VECTOR COUNT ---")
    test_vector_count()

    print("\n--- TEST HYBRID SEARCH ---")
    test_hybrid_search()

    print("\n--- TEST OLLAMA RAG ANSWER ---")
    test_ollama_answer()

    print("\n✅ ALL TESTS PASSED\n")


if __name__ == "__main__":
    run_full_test()
set up a agent to handle my dm
