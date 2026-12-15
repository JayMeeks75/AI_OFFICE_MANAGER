import os

BASE_DIR = "DOC_RAG_SYSTEM"

OLLAMA_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3"

EMBED_MODEL = "all-MiniLM-L6-v2"

VECTOR_DB_PATH = os.path.join(BASE_DIR, "vector_store", "chroma_db")

TOP_K = 5
MAX_CONTEXT_CHARS = 6000
