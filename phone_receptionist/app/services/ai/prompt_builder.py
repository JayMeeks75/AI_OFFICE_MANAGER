# app/services/ai/prompt_builder.py


class PromptBuilder:

    def build(self, session, user_text, intent, context):
        """
        Build structured prompt.
        """

        history = session.get("history", [])

        prompt = f"""
You are an AI receptionist.

Conversation history:
{history}

Customer said:
{user_text}

Detected intent:
{intent}

Relevant knowledge:
{context}

Respond clearly and helpfully.
"""

        return prompt.strip()