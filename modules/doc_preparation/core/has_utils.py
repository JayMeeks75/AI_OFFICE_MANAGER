"""
Hash Utilities Module
Safe hashing for files and text.
Production-ready for deduplication and integrity checks.
"""

import hashlib
import os
from typing import Optional


SUPPORTED_ALGORITHMS = {
    "sha256": hashlib.sha256,
    "md5": hashlib.md5,
    "sha1": hashlib.sha1,
}


# --------------------------------------------------
# Core Hash Function
# --------------------------------------------------
def _get_hasher(algorithm: str):
    algorithm = algorithm.lower()
    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}")
    return SUPPORTED_ALGORITHMS[algorithm]()


# --------------------------------------------------
# Hash Text
# --------------------------------------------------
def hash_text(
    text: str,
    algorithm: str = "sha256",
    normalize: bool = True
) -> str:
    """
    Hash a string safely.

    Args:
        text: Input string
        algorithm: Hash algorithm (default sha256)
        normalize: Normalize whitespace before hashing

    Returns:
        Hex digest string
    """

    if not isinstance(text, str):
        raise TypeError("hash_text expects a string")

    if normalize:
        text = " ".join(text.split())

    hasher = _get_hasher(algorithm)
    hasher.update(text.encode("utf-8"))

    return hasher.hexdigest()


# --------------------------------------------------
# Hash File (Streamed)
# --------------------------------------------------
def hash_file(
    filepath: str,
    algorithm: str = "sha256",
    chunk_size: int = 8192
) -> str:
    """
    Hash a file safely using streaming (large-file safe).

    Args:
        filepath: Path to file
        algorithm: Hash algorithm
        chunk_size: Bytes per read iteration

    Returns:
        Hex digest string
    """

    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File not found: {filepath}")

    hasher = _get_hasher(algorithm)

    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break
            hasher.update(chunk)

    return hasher.hexdigest()


# --------------------------------------------------
# Quick Integrity Compare
# --------------------------------------------------
def compare_files(file1: str, file2: str) -> bool:
    """
    Compare two files by SHA256.
    Returns True if identical.
    """

    return hash_file(file1) == hash_file(file2)


# --------------------------------------------------
# Safe Hash for Metadata ID
# --------------------------------------------------
def short_hash(text: str, length: int = 12) -> str:
    """
    Generate shortened stable ID hash.
    Useful for vector IDs.
    """

    full_hash = hash_text(text)
    return full_hash[:length]
