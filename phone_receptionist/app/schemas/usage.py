# app/schemas/usage.py

from pydantic import BaseModel


class UsageSummary(BaseModel):

    tenant_id: str
    event_count: int