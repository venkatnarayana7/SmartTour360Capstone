"""
Unit Tests — Hidden Cost Detector
"""
import pytest
from app.services.hidden_cost_detector import HiddenCostDetector

detector = HiddenCostDetector()


class TestHiddenCostDetector:

    def test_no_fees_returns_empty(self):
        result = detector.detect({"base_price_usd": 100})
        assert result == []

    def test_resort_fee_above_threshold_flagged(self):
        result = detector.detect({"base_price_usd": 100, "resort_fee": 10})  # 10% > 5% threshold
        types = [r["type"] for r in result]
        assert "Resort Fee" in types

    def test_high_severity_for_extreme_fees(self):
        result = detector.detect({"base_price_usd": 100, "resort_fee": 20})  # 20% >> 5% × 1.5
        resort = next(r for r in result if r["type"] == "Resort Fee")
        assert resort["severity"] == "HIGH"

    def test_multiple_fees_all_detected(self):
        result = detector.detect({
            "base_price_usd": 100,
            "resort_fee": 10,
            "fuel_surcharge": 15,
            "baggage_fee": 12,
        })
        assert len(result) == 3

    def test_fee_below_threshold_not_flagged(self):
        result = detector.detect({"base_price_usd": 100, "resort_fee": 2})  # 2% < 5%
        assert result == []
