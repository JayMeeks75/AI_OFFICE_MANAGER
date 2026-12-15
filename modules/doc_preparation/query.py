"""
Production Query Interface
Hybrid Search + Context Control + Ollama Integration
"""

from search.hybrid_engine import HybridSearchEngine
from rag.context_builder import build_context
from core.ollama_client import ask_ollama, ollama_available
from core.logger import log_error
from config import TOP_K


def main():
    print("\nDOC_RAG_SYSTEM Ready.")
    print("Type 'exit' to quit.\n")

    # Check Ollama first
    if not ollama_available():
        print("⚠ Ollama is not running or not reachable.")
        print("Start it with: ollama serve")
        return

    engine = HybridSearchEngine()

    while True:
        try:
            query = input("Ask: ").strip()

            if not query:
                continue

            if query.lower() == "exit":
                print("Exiting.")
                break

            # Hybrid retrieval
            docs = engine.search(query, k=TOP_K)

            if not docs:
                print("No documents found in database.")
                continue

            # Context auto-trim
            context = build_context(docs)

            prompt = f"""
You are a document assistant.
Answer ONLY using the provided context.
If the answer is not in the context, say "Not found in documents."

Context:
{context}

Question:
{query}

Answer:
"""

            response = ask_ollama(prompt)

            print("\nAnswer:\n")
            print(response.strip())
            print("\n" + "-" * 60 + "\n")

        except KeyboardInterrupt:
            print("\nInterrupted. Exiting.")
            break

        except Exception as e:
            log_error(f"Query failure: {e}")
            print("An error occurred. Check logs/system.log for details.")


if __name__ == "__main__":
    main()
