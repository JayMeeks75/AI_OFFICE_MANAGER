# app/services/business/call_service.py

import logging
from typing import Dict

from app.core.utils import generate_id, utc_iso

logger = logging.getLogger("call_service")


class CallService:

    def __init__(self):
        self.calls = {}

    def register_inbound_call(self, payload) -> Dict:
        """
        Register inbound call.
        """

        call_id = generate_id("call")

        self.calls[call_id] = {
            "id": call_id,
            "call_sid": payload.call_sid,
            "from": payload.from_number,
            "to": payload.to_number,
            "created_at": utc_iso(),
        }

        logger.info(
            "call_registered",
            extra={"call_id": call_id}
        )

        return {"status": "registered", "call_id": call_id}

    def create_call_record(self, payload) -> Dict:
        """
        Create or update call record.
        """

        call_id = generate_id("call")

        record = {
            "id": call_id,
            "call_sid": payload.call_sid,
            "tenant_id": payload.tenant_id,
            "from": payload.from_number,
            "to": payload.to_number,
            "created_at": utc_iso(),
        }

        self.calls[call_id] = record

        logger.info(
            "call_record_created",
            extra={"call_id": call_id}
        )

        return record