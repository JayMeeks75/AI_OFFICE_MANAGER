# app/services/ai/llm_service.py

import logging
import openai

from app.core.config import settings

logger = logging.getLogger("llm_service")

openai.api_key = settings.OPENAI_API_KEY


class LLMService:

    async def generate(self, prompt: str) -> str:
        """
        Generate LLM response.
        """

        try:
            response = openai.ChatCompletion.create(
                model=settings.OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": "You are a helpful receptionist."},
                    {"role": "user", "content": prompt},
                ],
                temperature=0.4,
                max_tokens=300
            )

            text = response["choices"][0]["message"]["content"]

            return text.strip()

        except Exception as exc:
            logger.exception("llm_generation_failed")
            raise exc