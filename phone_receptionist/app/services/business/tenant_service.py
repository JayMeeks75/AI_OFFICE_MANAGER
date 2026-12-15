# app/services/business/tenant_service.py

import logging

logger = logging.getLogger("tenant_service")


class TenantService:

    def __init__(self):
        self.tenants = {}

    def list_tenants(self):
        return list(self.tenants.values())

    def get_tenant(self, tenant_id):
        return self.tenants.get(tenant_id)

    def create_tenant(self, payload):

        tenant_id = payload.get("id")

        if tenant_id in self.tenants:
            raise ValueError("Tenant already exists")

        self.tenants[tenant_id] = payload

        logger.info(
            "tenant_created",
            extra={"tenant_id": tenant_id}
        )

        return payload

    def find_by_phone(self, phone):

        for tenant in self.tenants.values():
            if tenant.get("phone") == phone:
                return tenant

        return None