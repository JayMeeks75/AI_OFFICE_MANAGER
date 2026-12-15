"""
DOCUMENT PREP SYSTEM INSTALLER
Creates full project structure and installs dependencies.
"""

import os
import sys
import subprocess

BASE_DIR = "DOCUMENT_PREP"

FOLDERS = [
    "INBOX",
    "PROCESSED",
    "FAILED",
    "cleaned",
    "chunks",
    "metadata",
    "logs",
    "core"
]

CORE_FILES = {
    "core/loader.py": "",
    "core/cleaner.py": "",
    "core/chunker.py": "",
    "core/metadata_builder.py": "",
    "core/embedder.py": "",
    "core/utils.py": "",
}

REQUIREMENTS = [
    "pdfplumber",
    "python-docx",
    "beautifulsoup4",
    "pytesseract",
    "Pillow",
    "tqdm",
    "sentence-transformers",
    "chromadb"
]


def create_structure():
    os.makedirs(BASE_DIR, exist_ok=True)

    for folder in FOLDERS:
        os.makedirs(os.path.join(BASE_DIR, folder), exist_ok=True)

    for file, content in CORE_FILES.items():
        path = os.path.join(BASE_DIR, file)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    with open(os.path.join(BASE_DIR, "requirements.txt"), "w") as f:
        for r in REQUIREMENTS:
            f.write(r + "\n")


def install_requirements():
    subprocess.check_call([sys.executable, "-m", "pip", "install", *REQUIREMENTS])


if __name__ == "__main__":
    print("Creating folder structure...")
    create_structure()
    print("Installing dependencies...")
    install_requirements()
    print("DONE. DOCUMENT_PREP ready.")
main
