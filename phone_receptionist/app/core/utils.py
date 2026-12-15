from datetime import datetime


def utc_now() -> datetime:
    return datetime.utcnow()# app/core/utils.py

import uuid
import re
from datetime import datetime, timezone
from typing import Any, Dict, Optional


# ---------------------------------------------------------
# UUID HELPERS
# ---------------------------------------------------------

def generate_id(prefix: Optional[str] = None) -> str:
    """
    Generate a unique ID.

    Example:
        call_9f81a9c0c6
        tenant_19a72bc901
    """

    uid = uuid.uuid4().hex[:10]

    if prefix:
        return f"{prefix}_{uid}"

    return uid


# ---------------------------------------------------------
# TIME HELPERS
# ---------------------------------------------------------

def utc_now() -> datetime:
    """
    Returns timezone-aware UTC timestamp.
    """
    return datetime.now(timezone.utc)


def utc_iso() -> str:
    """
    Returns ISO formatted UTC timestamp.
    """
    return utc_now().isoformat()


# ---------------------------------------------------------
# PHONE NORMALIZATION
# ---------------------------------------------------------

_phone_cleaner = re.compile(r"[^\d+]")

def normalize_phone(phone: str) -> str:
    """
    Normalize phone numbers to E.164-like format.

    Example:
        "(555) 123-4567" -> "+15551234567"
    """

    phone = _phone_cleaner.sub("", phone)

    if not phone.startswith("+"):
        phone = f"+{phone}"

    return phone


# ---------------------------------------------------------
# STRING HELPERS
# ---------------------------------------------------------

def normalize_text(text: str) -> str:
    """
    Normalize user input text.
    """

    text = text.strip()
    text = re.sub(r"\s+", " ", text)

    return text


# ---------------------------------------------------------
# DICTIONARY HELPERS
# ---------------------------------------------------------

def safe_get(data: Dict[str, Any], key: str, default: Any = None) -> Any:
    """
    Safe dictionary access helper.
    """

    if key not in data:
        return default

    return data[key]


def remove_none_values(data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Remove None values from dictionaries.
    Useful for DB updates.
    """

    return {k: v for k, v in data.items() if v is not None}