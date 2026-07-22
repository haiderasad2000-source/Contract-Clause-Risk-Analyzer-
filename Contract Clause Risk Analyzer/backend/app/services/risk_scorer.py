from typing import List, Dict
from .embedding_engine import EmbeddingEngine
from .standard_clauses import get_standard_clauses

class RiskScorer:
    def __init__(self):
        self.embedder = EmbeddingEngine()
        self.standard_clauses = get_standard_clauses()
        self.risk_thresholds = {
            "high": 0.6,
            "medium": 0.8
        }

    def score_clause(self, clause_text: str) -> Dict:
        similarities = self.embedder.compute_similarity(clause_text)
        best_idx, best_score = similarities[0] if similarities else (None, 0.0)

        risk_score = 1.0 - best_score
        risk_score = max(0.0, min(1.0, risk_score))

        if best_score < self.risk_thresholds["high"]:
            risk_level = "high"
        elif best_score < self.risk_thresholds["medium"]:
            risk_level = "medium"
        else:
            risk_level = "low"

        match_text = self.standard_clauses[best_idx]['text'] if best_idx is not None else "No match"
        category = self.standard_clauses[best_idx]['category'] if best_idx is not None else "Unknown"
        explanation = f"Clause deviates from standard {category} clause (similarity: {best_score:.2f}). "
        if risk_level == "high":
            explanation += "Consider revising to align with industry standards."
        elif risk_level == "medium":
            explanation += "Some deviations present; review for potential exposure."
        else:
            explanation += "Clause is largely standard."

        return {
            "risk_score": risk_score,
            "risk_level": risk_level,
            "best_match": match_text,
            "best_score": best_score,
            "category": category,
            "explanation": explanation
        }
