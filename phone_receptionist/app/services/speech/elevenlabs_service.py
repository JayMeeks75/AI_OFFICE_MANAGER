"""
ElevenLabs Text-to-Speech Service
Safe production version.
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs

load_dotenv()

DEFAULT_VOICE = "21m00Tcm4TlvDq8ikWAM"

AUDIO_DIR = Path("audio")
AUDIO_DIR.mkdir(exist_ok=True)


class ElevenLabsService:

    def __init__(self):

        api_key = os.getenv("ELEVENLABS_API_KEY")

        if not api_key:
            raise ValueError(
                "ELEVENLABS_API_KEY is missing. Add it to your .env file."
            )

        self.client = ElevenLabs(api_key=api_key)

    def synthesize(
        self,
        text: str,
        filename: str = "response.mp3",
        voice_id: str = DEFAULT_VOICE,
    ) -> Path:

        output_path = AUDIO_DIR / filename

        audio_stream = self.client.text_to_speech.convert(
            text=text,
            voice_id=voice_id,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128"
        )

        with open(output_path, "wb") as f:
            for chunk in audio_stream:
                f.write(chunk)

        return output_path