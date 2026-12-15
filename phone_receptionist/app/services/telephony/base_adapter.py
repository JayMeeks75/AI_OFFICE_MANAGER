# app/services/telephony/base_adapter.py

from abc import ABC, abstractmethod


class VoiceAdapter(ABC):
    """
    Base interface for telephony providers (Twilio, SIP, etc.)
    """

    @abstractmethod
    async def greet(self, tenant_name: str) -> str:
        pass

    @abstractmethod
    async def record(self) -> str:
        pass

    @abstractmethod
    async def speak(self, text: str) -> str:
        pass