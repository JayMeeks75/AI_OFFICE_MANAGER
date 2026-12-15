from pydantic import BaseModel, Field


class InboundCallRequest(BaseModel):
    call_sid: str = Field(..., min_length=3)
    from_number: str
    to_number: str
    tenant_name: str = "Default Tenant"


class CallHandleRequest(BaseModel):
    call_sid: str = Field(..., min_length=3)
    caller_text: str = Field(..., min_length=1)
    tenant_name: str = "Default Tenant"
