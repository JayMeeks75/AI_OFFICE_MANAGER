# app/api/routes/subscriptions.py

import logging
from fastapi import APIRouter, Depends

from app.services.business.subscription_service import SubscriptionService
from app.core.security import verify_api_key

logger = logging.getLogger("subscriptions_route")

router = APIRouter()

subscription_service = SubscriptionService()


@router.get("/plans")
def get_plans() -> dict:
    """
    Public endpoint that returns available subscription plans.
    """

    plans = subscription_service.get_plan_catalog()

    logger.info(
        "plans_requested",
        extra={"plan_count": len(plans)}
    )

    return {"plans": plans}


@router.get("/{tenant_id}", dependencies=[Depends(verify_api_key)])
def get_subscription(tenant_id: str) -> dict:
    """
    Fetch tenant subscription details.
    """

    subscription = subscription_service.get_subscription(tenant_id)

    return {"subscription": subscription}