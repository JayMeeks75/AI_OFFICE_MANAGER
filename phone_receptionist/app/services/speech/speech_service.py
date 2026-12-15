"""
Unified Speech Service
"""

from pathlib import Path
from .elevenlabs_service import ElevenLabsService


class SpeechService:

    def __init__(self):
        self.tts = ElevenLabsService()

    def speak(self, text: str) -> Path:
        return self.tts.synthesize(text)