"""
Text Normalizer
Preserves structure while cleaning noise.
Safe for legal, technical, and structured documents.
"""

import re
import unicodedata


def normalize_text(
    text: str,
    preserve_paragraphs: bool = True,
    strip_control_chars: bool = True
) -> str:
    if not text or not isinstance(text, str):
        return ""

    # Normalize unicode (fix weird quotes, accents, etc.)
    text = unicodedata.normalize("NFKC", text)

    # Remove null bytes and control characters
    if strip_control_chars:
        text = re.sub(r"[\x00-\x08\x0B-\x1F\x7F]", "", text)

    # Normalize Windows/Mac line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Collapse excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    if preserve_paragraphs:
        # Clean spaces inside lines but keep newlines
        lines = []
        for line in text.split("\n"):
            cleaned_line = re.sub(r"[ \t]+", " ", line).strip()
            lines.append(cleaned_line)
        text = "\n".join(lines)
    else:
        # Full flatten mode
        text = re.sub(r"\s+", " ", text)

    return text.strip()
