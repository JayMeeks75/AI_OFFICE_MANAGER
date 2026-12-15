bthcdfh"""
Document Classifier Module
Lightweight rule-based + keyword weighted classification.
Safe for ingestion pipeline.
"""

import re
from typing import Dict, Tuple


class DocumentClassifier:
    def __init__(self):
        # Domain keyword weights
        self.categories = {
            "legal": [
                "contract", "agreement", "clause", "liability",
                "termination", "jurisdiction", "plaintiff",
                "defendant", "hereby", "witnesseth"
            ],
            "financial": [
                "invoice", "balance", "payment", "interest",
                "tax", "revenue", "expense", "profit",
                "loss", "statement"
            ],
            "technical": [
                "api", "function", "algorithm", "database",
                "server", "architecture", "protocol",
                "model", "deployment"
            ],
            "medical": [
                "diagnosis", "treatment", "patient",
                "symptom", "clinical", "therapy",
                "medication", "dosage"
            ],
            "general": []
        }

    # ---------------------------
    # Clean and normalize
    # ---------------------------
    def _normalize(self, text: str) -> str:
        if not text:
            return ""
        text = text.lower()
        text = re.sub(r"\s+", " ", text)
        return text

    # ---------------------------
    # Score text against category
    # ---------------------------
    def _score_category(self, text: str, keywords: list) -> int:
        score = 0
        for word in keywords:
            score += text.count(word)
        return score

    # ---------------------------
    # Public classify method
    # ---------------------------
    def classify(self, text: str) -> Tuple[str, float]:
        """
        Returns:
            (category, confidence_score)
        """

        if not text or not isinstance(text, str):
            return "unknown", 0.0

        text = self._normalize(text[:10000])  # limit size for speed

        scores: Dict[str, int] = {}

        for category, keywords in self.categories.items():
            if not keywords:
                continue
            scores[category] = self._score_category(text, keywords)

        if not scores:
            return "general", 0.0

        best_category = max(scores, key=scores.get)
        best_score = scores[best_category]

        total_score = sum(scores.values())

        if total_score == 0:
            return "general", 0.0

        confidence = round(best_score / total_score, 3)

        return best_category, confidence
