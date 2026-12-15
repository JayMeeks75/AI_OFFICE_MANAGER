# app/schemas/call.py

from pydantic import BaseModel


class InboundCallRequest(BaseModel):

    call_sid: str
    from_number: str
    to_number: str


class CallHandleRequest(BaseModel):

    call_sid: str
    tenant_id: str
    from_number: str
    to_number: str