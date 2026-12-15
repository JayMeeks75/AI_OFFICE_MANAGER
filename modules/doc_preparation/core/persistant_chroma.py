"""
Persistent Chroma Engine
True disk-backed vector storage.
Restart-safe and production-clean.
"""

import os
from typing import List, Dict, Optional

import chromadb
from chromadb.config import Settings
from chromadb.utils import embedding_functions

from config import VECTOR_DB_PATH, EMBED_MODEL
from core.logger import log_info, log_error


# --------------------------------------------------
# Ensure Storage Directory Exists
# --------------------------------------------------

os.makedirs(VECTOR_DB_PATH, exist_ok=True)


# --------------------------------------------------
# Embedding Function (Chroma-native)
# --------------------------------------------------

embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name=EMBED_MODEL
)


# --------------------------------------------------
# Persistent Client
# --------------------------------------------------

client = chromadb.Client(
    Settings(
        persist_directory=VECTOR_DB_PATH,
        anonymized_telemetry=False
    )
)


# --------------------------------------------------
# Collection Creation (Deterministic)
# --------------------------------------------------

collection = client.get_or_create_collection(
    name="documents",
    embedding_function=embedding_function,
    metadata={"hnsw:space": "cosine"}
)


# --------------------------------------------------
# Public API
# --------------------------------------------------

def add_documents(
    documents: List[str],
    metadatas: Optional[List[Dict]] = None,
    ids: Optional[List[str]] = None,
    batch_size: int = 64
):
    if not documents:
        return

    try:
        for i in range(0, len(documents), batch_size):
            batch_docs = documents[i:i+batch_size]
            batch_meta = metadatas[i:i+batch_size] if metadatas else None
            batch_ids = ids[i:i+batch_size] if ids else None

            collection.upsert(
                documents=batch_docs,
                metadatas=batch_meta,
                ids=batch_ids
            )

        log_info(f"Persisted {len(documents)} documents to Chroma.")

    except Exception as e:
        log_error(f"Chroma upsert failed: {e}")
        raise


def search(query: str, k: int = 5):
    try:
        results = collection.query(
            query_texts=[query],
            n_results=k,
            include=["documents", "metadatas", "distances"]
        )
        return results
    except Exception as e:
        log_error(f"Chroma search failed: {e}")
        raise


def count() -> int:
    try:
        return collection.count()
    except Exception as e:
        log_error(f"Chroma count failed: {e}")
        return 0


def reset():
    try:
        client.delete_collection("documents")
        global collection
        collection = client.get_or_create_collection(
            name="documents",
            embedding_function=embedding_function,
            metadata={"hnsw:space": "cosine"}
        )
        log_info("Chroma collection reset.")
    except Exception as e:
        log_error(f"Chroma reset failed: {e}")
        raise
