from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

class ClauseRisk(BaseModel):
    clause_index: int
    clause_text: str
    risk_score: float
    risk_level: str
    matched_benchmark: str
    explanation: str

class AnalysisRequest(BaseModel):
    filename: str

class AnalysisResponse(BaseModel):
    id: str
    filename: str
    clause_count: int
    overall_risk_score: float
    clauses: List[Dict[str, Any]]
    annotated_pdf_url: Optional[str]
    created_at: datetime
