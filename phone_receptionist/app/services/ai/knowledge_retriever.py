# app/services/ai/knowledge_retriever.py


class KnowledgeRetriever:

    def __init__(self):
        self.knowledge_base = {
            "hours": "We are open Monday to Friday from 9am to 6pm.",
            "location": "We are located at 123 Main Street.",
            "pricing": "Our basic services start at $50."
        }

    def search(self, query: str) -> str:

        query = query.lower()

        if "hour" in query:
            return self.knowledge_base["hours"]

        if "location" in query or "where" in query:
            return self.knowledge_base["location"]

        if "price" in query or "cost" in query:
            return self.knowledge_base["pricing"]

        return ""