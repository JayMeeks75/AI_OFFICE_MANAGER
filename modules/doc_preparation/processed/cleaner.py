import re
import unicodedata


def clean_text(text: str) -> str:
    if not text or not isinstance(text, str):
        return ""

    # Normalize unicode (fix weird quotes, spacing, etc.)
    text = unicodedata.normalize("NFKC", text)

    # Normalize line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove control characters (but keep newline and tab)
    text = re.sub(r"[^\x09\x0A\x20-\x7E]", "", text)

    # Clean extra spaces inside lines (not across lines)
    lines = []
    for line in text.split("\n"):
        line = re.sub(r"[ \t]+", " ", line).strip()
        lines.append(line)

    text = "\n".join(lines)

    # Collapse excessive blank lines (keep max 2)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()
