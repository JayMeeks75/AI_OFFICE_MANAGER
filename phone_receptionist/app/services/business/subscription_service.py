# app/services/business/subscription_service.py

import json
from pathlib import Path


class SubscriptionService:
    """
    Handles subscription plans and tenant subscription lookups.
    """

    def __init__(self):

        self.plan_file = Path("config/plans/plans.json")

        self.plans = self._load_plans()

    def _load_plans(self):

        if not self.plan_file.exists():
            raise FileNotFoundError(
                f"Plan file not found: {self.plan_file}"
            )

        with open(self.plan_file, "r", encoding="utf-8") as f:
            return json.load(f)

    def get_plan_catalog(self):

        return self.plans

    def get_subscription(self, tenant_id: str):

        # Example placeholder logic
        return {
            "tenant_id": tenant_id,
            "plan": "starter"
        }