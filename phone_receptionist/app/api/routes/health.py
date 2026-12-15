# app/api/routes/health.py

from fastapi import APIRouter, status

from app.core.config import settings
from app.core.utils import utc_iso

router = APIRouter()


@router.get("/health", status_code=status.HTTP_200_OK)
def health() -> dict:
    """
    Liveness probe.
    Confirms the API process is running.
    """
    return {
        "status": "ok",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
        "timestamp": utc_iso(),
    }


@router.get("/health/ready", status_code=status.HTTP_200_OK)
def readiness() -> dict:
    """
    Readiness probe.
    Can be extended later with database, Redis, and external dependency checks.
    """
    checks = {
        "api": "ok",
        "config": "ok",
    }

    return {
        "status": "ready",
        "service": settings.APP_NAME,
        "checks": checks,
        "timestamp": utc_iso(),
    }