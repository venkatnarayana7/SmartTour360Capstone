"""
Unit Tests — Ethical Guardrails (5 rules + patent IF-THEN rule)
"""
import pytest
from app.services.ethical_guardrails import EthicalGuardrail, apply_patent_ethical_rule

guardrail = EthicalGuardrail()

BASE_CTX = {
    "base_price": 100,
    "offered_price": 105,
    "flag": "YELLOW",
    "partner_override": False,
    "data_age_seconds": 300,
    "safety_rank": 1,
    "revenue_rank": 1,
    "explanation_sources": ["Open-Meteo"],
}


class TestEthicalGuardrails:

    def test_all_rules_pass_on_clean_context(self):
        ok, violations = guardrail.validate(BASE_CTX)
        assert ok
        assert violations == []

    def test_price_discrimination_detected(self):
        ctx = {**BASE_CTX, "offered_price": 120}   # >15%
        ok, violations = guardrail.validate(ctx)
        assert not ok
        assert "PRICE_DISCRIMINATION" in violations

    def test_safety_suppression_blocked(self):
        ctx = {**BASE_CTX, "flag": "RED", "partner_override": True}
        ok, violations = guardrail.validate(ctx)
        assert not ok
        assert "SAFETY_SUPPRESSION_ATTEMPT" in violations

    def test_stale_data_violation(self):
        ctx = {**BASE_CTX, "data_age_seconds": 1200}  # 20 min > 15 min
        ok, violations = guardrail.validate(ctx)
        assert not ok
        assert "STALE_DATA_USAGE" in violations

    def test_revenue_bias_blocked(self):
        ctx = {**BASE_CTX, "data_age_seconds": 100, "safety_rank": 5, "revenue_rank": 1}
        ok, violations = guardrail.validate(ctx)
        assert not ok
        assert "FILTER_BIAS_REVENUE_OVERRIDE" in violations

    def test_ungrounded_ai_output_blocked(self):
        ctx = {**BASE_CTX, "explanation_sources": []}
        ok, violations = guardrail.validate(ctx)
        assert not ok
        assert "UNGROUNDED_AI_OUTPUT" in violations


class TestPatentIFTHENRule:

    def test_high_ethical_score_when_all_conditions_met(self):
        result = apply_patent_ethical_rule({
            "eco_score": 0.9, "weather_severity_index": 1.5, "price_fairness_score": 0.9
        })
        assert result["ethical_score"] == "HIGH"
        assert result["safety_index"] == "STABLE"

    def test_moderate_when_only_eco_friendly(self):
        result = apply_patent_ethical_rule({
            "eco_score": 0.8, "weather_severity_index": 8.0, "price_fairness_score": 0.5
        })
        assert result["ethical_score"] == "MODERATE"

    def test_low_when_no_conditions_met(self):
        result = apply_patent_ethical_rule({
            "eco_score": 0.2, "weather_severity_index": 9.0, "price_fairness_score": 0.3
        })
        assert result["ethical_score"] == "LOW"
        assert result["safety_index"] == "CAUTION"
