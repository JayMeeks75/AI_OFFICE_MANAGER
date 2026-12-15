# app/schemas/subscription.py

from pydantic import BaseModel


class SubscriptionResponse(BaseModel):

    tenant_id: str
    plan: str