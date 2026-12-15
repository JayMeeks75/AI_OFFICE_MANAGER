from typing import List, Dict


class PromptBuilder:
    """
    Builds structured prompts for AI conversation models.
    Converts conversation history into a clean prompt format.
    """

    def __init__(self):
        self.system_prompt = (
            "You are a professional AI phone receptionist for a business. "
            "You are polite, concise, and helpful. "
            "Answer customer questions clearly and guide the conversation."
        )

    def format_history(self, history: List[Dict]) -> str:
        """
        Converts conversation history into a formatted dialogue.
        """

        conversation = []

        for message in history:
            role = message.get("role", "unknown")
            text = message.get("text", "")

            if role == "caller":
                conversation.append(f"Caller: {text}")

            elif role == "assistant":
                conversation.append(f"Receptionist: {text}")

        return "\n".join(conversation)

    def build_prompt(self, history: List[Dict], tenant: str) -> str:
        """
        Builds the final prompt sent to the AI engine.
        """

        formatted_history = self.format_history(history)

        prompt = f"""
{self.system_prompt}

Business Name: {tenant}

Conversation so far:
{formatted_history}

Receptionist:
"""

        return prompt.strip()