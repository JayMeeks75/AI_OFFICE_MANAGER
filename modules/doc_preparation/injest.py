import os
import shutil
from tqdm import tqdm
from core.loader import load_file
from core.cleaner import clean_text
from core.chunker import chunk_text
from core.hasher import file_hash
from core.vector_manager import add_documents

BASE = "DOC_RAG_SYSTEM"
INBOX = os.path.join(BASE, "INBOX")
PROCESSED = os.path.join(BASE, "PROCESSED")
FAILED = os.path.join(BASE, "FAILED")
HASH_DIR = os.path.join(BASE, "pipeline", "hashes")


def process_file(path):
    try:
        h = file_hash(path)
        hash_path = os.path.join(HASH_DIR, h + ".hash")

        if os.path.exists(hash_path):
            print("Duplicate skipped:", path)
            return

        raw = load_file(path)
        clean = clean_text(raw)
        chunks = chunk_text(clean)

        ids = [f"{h}_{i}" for i in range(len(chunks))]
        metadatas = [{"source": os.path.basename(path)} for _ in chunks]

        add_documents(chunks, metadatas, ids)

        open(hash_path, "w").close()

        shutil.move(path, os.path.join(PROCESSED, os.path.basename(path)))

    except Exception as e:
        print("FAILED:", e)
        shutil.move(path, os.path.join(FAILED, os.path.basename(path)))
        
    from search.hybrid_engine import HybridSearchEngine

	engine = HybridSearchEngine()
	engine._rebuild_bm25()



def run():
    files = os.listdir(INBOX)
    for file in tqdm(files):
        process_file(os.path.join(INBOX, file))


if __name__ == "__main__":
    run()
