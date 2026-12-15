from pydantic import BaseModel


class SubscriptionOut(BaseModel):
    tenant_name: str
    plan_code: str
    status: str
