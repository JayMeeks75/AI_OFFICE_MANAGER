# app/services/ai/ai_engine.py

import logging

from app.services.ai.llm_service import LLMService
from app.services.ai.prompt_builder import PromptBuilder
from app.services.ai.intent_detector import IntentDetector
from app.services.ai.knowledge_retriever import KnowledgeRetriever

logger = logging.getLogger("ai_engine")


class AIEngine:

    def __init__(self):
        self.llm = LLMService()
        self.prompt_builder = PromptBuilder()
        self.intent_detector = IntentDetector()
        self.knowledge = KnowledgeRetriever()

    async def process(self, session, text: str) -> str:
        """
        Full AI reasoning pipeline.
        """

        intent = self.intent_detector.detect(text)

        context = self.knowledge.search(text)

        prompt = self.prompt_builder.build(
            session=session,
            user_text=text,
            intent=intent,
            context=context
        )

        response = await self.llm.generate(prompt)

        logger.info(
            "ai_response_generated",
            extra={
                "intent": intent
            }
        )

        return response