# app/api/routes/calls.py

import logging
from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.call import InboundCallRequest, CallHandleRequest
from app.services.business.call_service import CallService
from app.core.security import verify_api_key

logger = logging.getLogger("calls_route")

router = APIRouter()


def get_call_service() -> CallService:
    return CallService()


@router.post("/inbound", status_code=status.HTTP_201_CREATED, dependencies=[Depends(verify_api_key)])
def inbound_call(
    payload: InboundCallRequest,
    service: CallService = Depends(get_call_service),
) -> dict:
    """
    Registers a new inbound call.
    Usually triggered by telephony integrations.
    Protected by API key.
    """
    try:
        result = service.register_inbound_call(payload)

        logger.info(
            "inbound_call_registered",
            extra={
                "call_sid": payload.call_sid,
                "from_number": payload.from_number,
                "to_number": payload.to_number,
            },
        )

        return result

    except ValueError as exc:
        logger.warning(
            "inbound_call_invalid",
            extra={"error": str(exc)},
        )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        logger.exception("inbound_call_failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to register inbound call",
        ) from exc


@router.post("/handle", status_code=status.HTTP_200_OK, dependencies=[Depends(verify_api_key)])
def handle_call(
    payload: CallHandleRequest,
    service: CallService = Depends(get_call_service),
) -> dict:
    """
    Handles call lifecycle events.
    Used by internal services or telephony adapters.
    Protected by API key.
    """
    try:
        result = service.create_call_record(payload)

        logger.info(
            "call_record_created",
            extra={
                "call_sid": payload.call_sid,
                "tenant_id": payload.tenant_id,
            },
        )

        return result

    except ValueError as exc:
        logger.warning(
            "invalid_call_request",
            extra={"error": str(exc)},
        )
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

    except Exception as exc:
        logger.exception("call_processing_failed")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Call processing failed",
        ) from exc