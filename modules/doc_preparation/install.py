import os
import sys
import subprocess

BASE = "DOC_RAG_SYSTEM"

FOLDERS = [
    "INBOX",
    "PROCESSED",
    "FAILED",
    "pipeline/cleaned",
    "pipeline/metadata",
    "pipeline/hashes",
    "vector_store/chroma_db",
    "logs",
    "core"
]

REQUIREMENTS = [
    "pdfplumber",
    "python-docx",
    "beautifulsoup4",
    "tqdm",
    "sentence-transformers",
    "chromadb",
    "numpy",
    "requests"
]


def create_structure():
    os.makedirs(BASE, exist_ok=True)

    for folder in FOLDERS:
        os.makedirs(os.path.join(BASE, folder), exist_ok=True)

    with open(os.path.join(BASE, "requirements.txt"), "w") as f:
        f.write("\n".join(REQUIREMENTS))


def install_deps():
    subprocess.check_call([sys.executable, "-m", "pip", "install", *REQUIREMENTS])


if __name__ == "__main__":
    create_structure()
    install_deps()
    print("DOC_RAG_SYSTEM READY.")
