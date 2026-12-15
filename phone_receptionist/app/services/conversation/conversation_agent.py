# app/services/conversation/conversation_agent.py

import logging

from app.services.ai.ai_engine import AIEngine
from app.services.conversation.session_manager import SessionManager

logger = logging.getLogger("conversation_agent")


class ConversationAgent:

    def __init__(self):
        self.ai_engine = AIEngine()
        self.sessions = SessionManager()

    async def handle_message(self, session_id: str, text: str) -> str:

        session = self.sessions.get(session_id)

        response = await self.ai_engine.process(session, text)

        self.sessions.append_history(session_id, text, response)

        logger.info(
            "conversation_turn",
            extra={
                "session_id": session_id
            }
        )

        return response