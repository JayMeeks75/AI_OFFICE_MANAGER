# app/services/conversation/receptionist_orchestrator.py

import logging

from app.services.conversation.conversation_agent import ConversationAgent

logger = logging.getLogger("receptionist_orchestrator")


class ReceptionistOrchestrator:

    def __init__(self):
        self.agent = ConversationAgent()

    async def handle_customer_input(self, session_id: str, text: str) -> str:

        logger.info(
            "customer_input_received",
            extra={"session_id": session_id}
        )

        response = await self.agent.handle_message(session_id, text)

        return response