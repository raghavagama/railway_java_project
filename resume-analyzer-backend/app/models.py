from typing import List
from pydantic import BaseModel


class ScoreBreakdown(BaseModel):
    structure: float
    skillMatch: float
    experience: float
    language: float
    ats: float


class ResumeResult(BaseModel):
    id: str
    fileName: str
    score: float  # 0–100
    breakdown: ScoreBreakdown
    strengths: List[str]
    suggestions: List[str]


