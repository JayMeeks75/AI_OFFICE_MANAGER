from app.services.telephony.base import TelephonyAdapter


class TwilioAdapter(TelephonyAdapter):
    def answer_call(self, call_sid: str) -> dict:
        return {"provider": "twilio", "action": "answer_call", "call_sid": call_sid}

    def play_audio(self, call_sid: str, audio_reference: str) -> dict:
        return {
            "provider": "twilio",
            "action": "play_audio",
            "call_sid": call_sid,
            "audio_reference": audio_reference,
        }

    def hangup(self, call_sid: str) -> dict:
        return {"provider": "twilio", "action": "hangup", "call_sid": call_sid}
