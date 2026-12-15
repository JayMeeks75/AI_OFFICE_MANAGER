# app/core/security.py

import hmac
import hashlib
import base64
from typing import Optional

from fastapi import Header, HTTPException, Request, status

from app.core.config import settings


# ---------------------------------------------------------
# API KEY AUTHENTICATION
# ---------------------------------------------------------

def verify_api_key(x_api_key: Optional[str] = Header(default=None)) -> None:
    """
    Simple API key authentication.
    Used for internal or admin endpoints.
    """

    if settings.API_KEY is None:
        # API key disabled
        return

    if x_api_key != settings.API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key",
        )


# ---------------------------------------------------------
# TWILIO SIGNATURE VERIFICATION
# ---------------------------------------------------------

def verify_twilio_request(
    request: Request,
    twilio_signature: Optional[str] = Header(default=None, alias="X-Twilio-Signature"),
) -> None:
    """
    Verifies that incoming webhook requests actually come from Twilio.
    """

    if not settings.TWILIO_AUTH_TOKEN:
        return

    if not twilio_signature:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Missing Twilio signature",
        )

    url = str(request.url)

    # Twilio verification algorithm
    data = url.encode()

    digest = hmac.new(
        settings.TWILIO_AUTH_TOKEN.encode(),
        data,
        hashlib.sha1,
    ).digest()

    computed_signature = base64.b64encode(digest).decode()

    if not hmac.compare_digest(computed_signature, twilio_signature):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid Twilio signature",
        )


# ---------------------------------------------------------
# OPTIONAL JWT HELPERS (future use)
# ---------------------------------------------------------

def verify_bearer_token(authorization: Optional[str] = Header(default=None)) -> str:
    """
    Simple bearer token verification placeholder.
    """

    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing Authorization header",
        )

    parts = authorization.split()

    if len(parts) != 2 or parts[0].lower() != "bearer":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid Authorization header",
        )

    token = parts[1]

    # Placeholder validation
    if settings.JWT_SECRET and token != settings.JWT_SECRET:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        )

    return token