"""
Utility Helpers
Lightweight, dependency-free, reusable functions.
"""

import os
import uuid
from typing import List


# --------------------------------------------------
# Safe UUID Generator
# --------------------------------------------------

def generate_ids(count: int) -> List[str]:
    return [str(uuid.uuid4()) for _ in range(count)]


# --------------------------------------------------
# Safe Directory Creation
# --------------------------------------------------

def ensure_dir(path: str):
    os.makedirs(path, exist_ok=True)


# --------------------------------------------------
# Safe List Chunking (Batching)
# --------------------------------------------------

def batch_list(items: List, batch_size: int):
    for i in range(0, len(items), batch_size):
        yield items[i:i + batch_size]


# --------------------------------------------------
# Safe Text Trim
# --------------------------------------------------

def trim_text(text: str, max_chars: int) -> str:
    if not text:
        return ""
    return text[:max_chars]
