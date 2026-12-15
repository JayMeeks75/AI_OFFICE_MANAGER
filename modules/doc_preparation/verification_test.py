from core.vector_manager import search
from core.ollama_client import ask_ollama

def main():
    while True:
        query = input("\nAsk: ")
        if query.lower() == "exit":
            break

        docs = search(query)

        context = "\n\n".join(docs)

        prompt = f"""
You are a document assistant.
Answer ONLY using the provided context.

Context:
{context}import os
from ingest import process_file
from core.vector_manager import search
from core.ollama_client import ask_ollama

TEST_FILE = "DOC_RAG_SYSTEM/INBOX/test_doc.txt"

def create_test_file():
    with open(TEST_FILE, "w") as f:
        f.write("The capital of France is Paris.")

def run_test():
    create_test_file()
    process_file(TEST_FILE)

    docs = search("What is the capital of France?", 3)
    context = "\n".join(docs)

    prompt = f"""
Use only this context:
{context}

Question: What is the capital of France?
Answer:
"""

    response = ask_ollama(prompt)
    print("\nTest Response:\n", response)

if __name__ == "__main__":
    run_test()


Question:
{query}

Answer:
"""

        response = ask_ollama(prompt)
        print("\nAnswer:\n", response)


if __name__ == "__main__":
    main()
health_check
