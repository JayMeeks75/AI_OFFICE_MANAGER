# app/api/routes/usage.py

import logging
from fastapi import APIRouter, Depends, HTTPException, status

from app.services.business.usage_meter import UsageMeter
from app.core.security import verify_api_key

logger = logging.getLogger("usage_route")

router = APIRouter()

usage_meter = UsageMeter()


@router.get("/summary/{tenant_id}", dependencies=[Depends(verify_api_key)])
def usage_summary(tenant_id: str) -> dict:
    """
    Returns usage summary for a tenant.
    """

    try:
        summary = usage_meter.summary(tenant_id)

        logger.info(
            "usage_summary_requested",
            extra={"tenant_id": tenant_id}
        )

        return summary

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc)
        ) from exc


@router.get("/events/{tenant_id}", dependencies=[Depends(verify_api_key)])
def usage_events(tenant_id: str) -> dict:
    """
    Returns detailed usage events.
    """

    events = usage_meter.events(tenant_id)

    return {"events": events}