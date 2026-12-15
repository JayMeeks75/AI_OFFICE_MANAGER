# app/services/ai/intent_detector.py


class IntentDetector:

    def detect(self, text: str) -> str:

        text = text.lower()

        if "appointment" in text:
            return "book_appointment"

        if "hours" in text:
            return "business_hours"

        if "location" in text:
            return "location_request"

        if "price" in text:
            return "pricing_question"

        return "general_question"