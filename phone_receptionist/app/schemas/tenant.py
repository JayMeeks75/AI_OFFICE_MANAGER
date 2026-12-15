# app/schemas/tenant.py

from pydantic import BaseModel


class TenantCreate(BaseModel):

    id: str
    name: str
    phone: str


class TenantResponse(BaseModel):

    id: str
    name: str
    phone: str