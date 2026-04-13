"""
Unit Tests — Risk Calculator
Tests: GREEN/YELLOW/RED flag logic, clamping [0,1], weighted component math.
"""
import pytest
from app.services.risk_calculator import RiskCalculator

calc = RiskCalculator()


class TestRiskCalculator:

    def test_green_flag_safe_data(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 5,  "location_id": "TEST-01"},
            weather_data={"weather_severity_index": 1},
            eco_data={"air_quality_index": 20},
            location_id="TEST-01",
        )
        assert payload.flag == "GREEN"
        assert payload.risk_score < 0.35

    def test_red_flag_extreme_data(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 95, "location_id": "TEST-02"},
            weather_data={"weather_severity_index": 9},
            eco_data={"air_quality_index": 400},
            location_id="TEST-02",
        )
        assert payload.flag == "RED"
        assert payload.risk_score >= 0.70

    def test_yellow_flag_moderate_data(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 40, "location_id": "TEST-03"},
            weather_data={"weather_severity_index": 5},
            eco_data={"air_quality_index": 100},
            location_id="TEST-03",
        )
        assert payload.flag == "YELLOW"
        assert 0.35 <= payload.risk_score < 0.70

    def test_risk_score_clamped_between_0_and_1(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 9999},
            weather_data={"weather_severity_index": 99},
            eco_data={"air_quality_index": 9999},
            location_id="TEST-04",
        )
        assert 0.0 <= payload.risk_score <= 1.0

    def test_components_weighted_sum_matches_risk_score(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 50},
            weather_data={"weather_severity_index": 5},
            eco_data={"air_quality_index": 150},
            location_id="TEST-05",
        )
        expected_R = round(
            0.45 * payload.components["structural"] +
            0.35 * payload.components["situational"] +
            0.20 * payload.components["environmental"],
            4,
        )
        assert abs(payload.risk_score - expected_R) < 0.001

    def test_red_flag_includes_alternatives(self):
        payload = calc.calculate(
            crime_data={"incidents_per_1000": 95},
            weather_data={"weather_severity_index": 9},
            eco_data={"air_quality_index": 400},
            location_id="TEST-06",
        )
        if payload.flag == "RED":
            assert len(payload.alternatives) > 0
