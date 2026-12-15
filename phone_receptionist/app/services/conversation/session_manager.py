# app/services/conversation/session_manager.py

import logging

logger = logging.getLogger("session_manager")


class SessionManager:

    def __init__(self):
        self.sessions = {}

    def get(self, session_id: str):

        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "history": []
            }

        return self.sessions[session_id]

    def append_history(self, session_id, user_text, ai_text):

        session = self.get(session_id)

        session["history"].append({
            "user": user_text,
            "assistant": ai_text
        })