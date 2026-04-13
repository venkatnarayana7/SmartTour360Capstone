"""
Ethical Guardrails — 5 Hard-coded Rules + Patent IF-THEN Decision Rule.
All rules are enforced at booking/evaluation time. Violations are logged.
Fail-safe: any rule that errors counts as a violation.
"""
from typing import Tuple

ETHICAL_RULES = [
    {
        "id": "PRICE_FAIRNESS_01",
        "description": "Price premium must never exceed 15% above base rate",
        "check": lambda ctx: ctx.get("offered_price", 0) <= ctx.get("base_price", 0) * 1.15,
        "violation": "PRICE_DISCRIMINATION",
    },
    {
        "id": "SAFETY_OVERRIDE_BLOCK",
        "description": "Partner incentives cannot suppress RED safety flags",
        "check": lambda ctx: not (ctx.get("flag") == "RED" and ctx.get("partner_override", False)),
        "violation": "SAFETY_SUPPRESSION_ATTEMPT",
    },
    {
        "id": "DATA_STALENESS_01",
        "description": "Safety data must not be older than 15 minutes for live evaluations",
        "check": lambda ctx: ctx.get("data_age_seconds", 0) <= 900,
        "violation": "STALE_DATA_USAGE",
    },
    {
        "id": "REVENUE_BIAS_BLOCK",
        "description": "Revenue-driven ranking must never displace higher-safety options",
        # safety_rank=1 means safest — must not be pushed >1 position down by revenue ranking
        "check": lambda ctx: ctx.get("safety_rank", 1) <= ctx.get("revenue_rank", 1) + 1,
        "violation": "FILTER_BIAS_REVENUE_OVERRIDE",
    },
    {
        "id": "GENAI_HALLUCINATION_GUARD",
        "description": "Any AI-generated text explanation must reference a validated data source",
        "check": lambda ctx: len(ctx.get("explanation_sources", [])) >= 1,
        "violation": "UNGROUNDED_AI_OUTPUT",
    },
]


def apply_patent_ethical_rule(destination_data: dict) -> dict:
    """
    Patent-specified IF-THEN Ethical Decision Rule (verbatim from Invention Disclosure):
    IF (Destination is Environmentally Friendly)
       AND (Weather Risk is Low)
       AND (Pricing Prediction is Fair)
    THEN Recommend with EthicalScore=High AND SafetyIndex=Stable
    """
    is_eco_friendly = destination_data.get("eco_score", 0) >= 0.7
    is_low_weather = destination_data.get("weather_severity_index", 10) <= 3.0
    is_fair_pricing = destination_data.get("price_fairness_score", 0) >= 0.8

    if is_eco_friendly and is_low_weather and is_fair_pricing:
        return {"ethical_score": "HIGH", "safety_index": "STABLE"}
    elif is_eco_friendly or is_fair_pricing:
        return {"ethical_score": "MODERATE", "safety_index": "MONITOR"}
    else:
        return {"ethical_score": "LOW", "safety_index": "CAUTION"}


class EthicalGuardrail:
    def validate(self, context: dict) -> Tuple[bool, list[str]]:
        """
        Run all 5 rules against the context dict.
        Returns (passed: bool, violations: list[str]).
        """
        violations = []
        for rule in ETHICAL_RULES:
            if not self._evaluate_rule(rule, context):
                violations.append(rule["violation"])
        return len(violations) == 0, violations

    def _evaluate_rule(self, rule: dict, context: dict) -> bool:
        try:
            return bool(rule["check"](context))
        except Exception:
            return False  # Fail safe — treat errors as violations
