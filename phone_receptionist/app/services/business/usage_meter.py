# app/services/business/usage_meter.py

import logging
from typing import Dict, List

logger = logging.getLogger("usage_meter")


class UsageMeter:
    """
    Tracks usage events for tenants.
    """

    def __init__(self):
        self._events: Dict[str, List[dict]] = {}

    def record(self, tenant_id: str, event: dict) -> None:
        """
        Record a usage event.
        """

        if tenant_id not in self._events:
            self._events[tenant_id] = []

        self._events[tenant_id].append(event)

        logger.info(
            "usage_event_recorded",
            extra={"tenant_id": tenant_id}
        )

    def summary(self, tenant_id: str) -> dict:
        """
        Return usage summary.
        """

        events = self._events.get(tenant_id, [])

        return {
            "tenant_id": tenant_id,
            "event_count": len(events)
        }

    def events(self, tenant_id: str) -> List[dict]:
        """
        Return usage events.
        """

        return self._events.get(tenant_id, [])