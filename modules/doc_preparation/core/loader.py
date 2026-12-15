"""
Robust Document Loader
Safe loading for multiple file types
"""

import os
import json
import csv
from bs4 import BeautifulSoup
import pdfplumber
from docx import Document
from core.logger import log_error, log_info


SUPPORTED_EXTENSIONS = {
    ".txt",
    ".pdf",
    ".docx",
    ".html",
    ".htm",
    ".md",
    ".json",
    ".csv"
}


# --------------------------------------------------
# Safe Text Read
# --------------------------------------------------
def _read_text_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        with open(path, "r", encoding="latin-1") as f:
            return f.read()


# --------------------------------------------------
# Load File
# --------------------------------------------------
def load_file(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f"File not found: {path}")

    ext = os.path.splitext(path)[1].lower()

    if ext not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {ext}")

    try:
        log_info(f"Loading file: {path}")

        if ext == ".txt" or ext == ".md":
            return _read_text_file(path)

        elif ext == ".pdf":
            text = []
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text.append(page_text)
            return "\n".join(text)

        elif ext == ".docx":
            doc = Document(path)
            return "\n".join(p.text for p in doc.paragraphs if p.text)

        elif ext in {".html", ".htm"}:
            html_content = _read_text_file(path)
            soup = BeautifulSoup(html_content, "html.parser")
            return soup.get_text(separator="\n")

        elif ext == ".json":
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return json.dumps(data, indent=2)

        elif ext == ".csv":
            rows = []
            with open(path, "r", encoding="utf-8") as f:
                reader = csv.reader(f)
                for row in reader:
                    rows.append(", ".join(row))
            return "\n".join(rows)

        else:
            raise ValueError(f"Unsupported file type: {ext}")

    except Exception as e:
        log_error(f"Failed to load file {path}: {e}")
        raise
