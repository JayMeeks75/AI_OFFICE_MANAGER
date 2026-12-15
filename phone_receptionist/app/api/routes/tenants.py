# app/api/routes/tenants.py

import logging
from fastapi import APIRouter, HTTPException, status, Depends

from app.services.business.tenant_service import TenantService
from app.core.security import verify_api_key

logger = logging.getLogger("tenants_route")

router = APIRouter()

tenant_service = TenantService()


@router.get("/", dependencies=[Depends(verify_api_key)])
def list_tenants() -> dict:
    """
    List all tenants.
    Protected by API key.
    """

    tenants = tenant_service.list_tenants()

    logger.info(
        "tenants_listed",
        extra={"count": len(tenants)}
    )

    return {"items": tenants}


@router.get("/{tenant_id}", dependencies=[Depends(verify_api_key)])
def get_tenant(tenant_id: str) -> dict:
    """
    Fetch a single tenant.
    """

    tenant = tenant_service.get_tenant(tenant_id)

    if not tenant:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tenant not found"
        )

    return tenant


@router.post("/", status_code=status.HTTP_201_CREATED, dependencies=[Depends(verify_api_key)])
def create_tenant(payload: dict) -> dict:
    """
    Create a new tenant.
    """

    try:
        tenant = tenant_service.create_tenant(payload)

        logger.info(
            "tenant_created",
            extra={"tenant_id": tenant["id"]}
        )

        return tenant

    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc)
        ) from exc