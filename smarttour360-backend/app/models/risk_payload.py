"""
Pydantic models for Risk Payload and Safety Evaluation.
"""
from dataclasses import dataclass, field
from typing import Literal
import time

FlagType = Literal["GREEN", "YELLOW", "RED"]


@dataclass
class RiskPayload:
    location_id: str
    risk_score: float
    flag: FlagType
    components: dict       # {"structural": float, "situational": float, "environmental": float}
    timestamp: float = field(default_factory=time.time)
    alternatives: list = field(default_factory=list)
    explanation: str = ""
    raw_advisory_level: int = 1
    raw_aqi: int = 50
    ml_risk_score: float = 0.0
