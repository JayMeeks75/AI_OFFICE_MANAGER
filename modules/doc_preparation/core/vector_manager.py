import chromadb
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer
from config import VECTOR_DB_PATH, EMBED_MODEL
from core.logger import log_info, log_error
import os

client = chromadb.Client(
    Settings(persist_directory=VECTOR_DB_PATH, anonymized_telemetry=False)
)

collection = client.get_or_create_collection("documents")

model = SentenceTransformer(EMBED_MODEL)

def embed_texts(texts):
    try:
        return model.encode(texts, show_progress_bar=False).tolist()
    except Exception as e:
        log_error(f"Embedding failed: {e}")
        raise

def add_documents(texts, metadatas, ids):
    try:
        embeddings = embed_texts(texts)
        collection.add(
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas,
            ids=ids
        )
        client.persist()
        log_info(f"Added {len(texts)} chunks to DB.")
    except Exception as e:
        log_error(f"Vector add failed: {e}")
        raise

def search(query, k):
    try:
        q_embed = model.encode([query]).tolist()
        results = collection.query(query_embeddings=q_embed, n_results=k)
        return results["documents"][0]
    except Exception as e:
        log_error(f"Search failed: {e}")
        raise
