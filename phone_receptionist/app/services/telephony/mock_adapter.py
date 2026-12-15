# app/services/telephony/mock_adapter.py

from app.services.telephony.base_adapter import VoiceAdapter


class MockAdapter(VoiceAdapter):
    """
    Used for local development and testing.
    """

    async def greet(self, tenant_name: str) -> str:
        return f"[MOCK GREETING] Hello from {tenant_name}"

    async def record(self) -> str:
        return "[MOCK RECORDING REQUEST]"

    async def speak(self, text: str) -> str:
        return f"[MOCK SPEAK] {text}"