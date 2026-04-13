"""
Unit Tests — Recommendation Engine
"""
import pytest
from app.services.recommendation_engine import RecommendationEngine

engine = RecommendationEngine()

CANDIDATES = [
    {"location_id": "LOC-A", "flag": "GREEN",  "eco_score": 0.9, "ethical_score": "HIGH",     "price_fairness_score": 0.95, "hidden_cost_count": 0, "carbon_delta": -10},
    {"location_id": "LOC-B", "flag": "YELLOW", "eco_score": 0.5, "ethical_score": "MODERATE",  "price_fairness_score": 0.70, "hidden_cost_count": 2, "carbon_delta": 5},
    {"location_id": "LOC-C", "flag": "RED",    "eco_score": 0.3, "ethical_score": "LOW",       "price_fairness_score": 0.40, "hidden_cost_count": 3, "carbon_delta": 20, "alternatives": ["LOC-A"]},
]


class TestRecommendationEngine:

    def test_green_flag_ranks_first(self):
        ranked = engine.rank(CANDIDATES)
        assert ranked[0].location_id == "LOC-A"

    def test_red_flag_ranks_last(self):
        ranked = engine.rank(CANDIDATES)
        assert ranked[-1].location_id == "LOC-C"

    def test_ranks_are_sequential(self):
        ranked = engine.rank(CANDIDATES)
        assert [r.rank for r in ranked] == list(range(1, len(ranked) + 1))

    def test_red_flag_includes_alternatives(self):
        ranked = engine.rank(CANDIDATES)
        red = next(r for r in ranked if r.safety_flag == "RED")
        assert len(red.alternatives) > 0

    def test_rationale_contains_safety_flag(self):
        ranked = engine.rank(CANDIDATES)
        for rec in ranked:
            assert rec.safety_flag in rec.rationale

    def test_overall_score_between_0_and_1(self):
        ranked = engine.rank(CANDIDATES)
        for rec in ranked:
            assert 0.0 <= rec.overall_score <= 1.0
