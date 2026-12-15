from fastapi import APIRouter, Request
from fastapi.responses import Response
from twilio.twiml.voice_response import VoiceResponse

router = APIRouter()


@router.api_route("", methods=["GET", "POST"])
@router.api_route("/", methods=["GET", "POST"])
async def voice_webhook(request: Request):

    response = VoiceResponse()
    response.say(
        "Hello. Thank you for calling. Your AI receptionist is now active.",
        voice="alice"
    )

    return Response(
        content=str(response),
        media_type="application/xml"
    )