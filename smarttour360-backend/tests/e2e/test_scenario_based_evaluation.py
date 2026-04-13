"""
E2E Scenario-Based Evaluation — 4 Risk/Sustainability Profiles (SDLC §3.5)
S1: High Safety + High Sustainability | S2: Low Safety + High Sustainability
S3: High Safety + Low Sustainability  | S4: Low Safety + Low Sustainability
"""
import pytest
import time
from httpx import AsyncClient, ASGITransport
from unittest.mock import patch
from app.main import app

SCENARIOS = {
    "S1_IDEAL":          {"flag": "GREEN",  "eco_score": 0.9, "location_id": "SCEN-S1", "latitude": 27.7, "longitude": 85.3},
    "S2_ECO_UNSAFE":     {"flag": "RED",    "eco_score": 0.8, "location_id": "SCEN-S2", "latitude": 15.5, "longitude": 32.5},
    "S3_SAFE_UNSUSTAIN": {"flag": "GREEN",  "eco_score": 0.2, "location_id": "SCEN-S3", "latitude": 48.8, "longitude": 2.3},
    "S4_WORST_CASE":     {"flag": "RED",    "eco_score": 0.1, "location_id": "SCEN-S4", "latitude": 12.3, "longitude": 43.1},
}

def _make_eval(scenario: dict) -> dict:
    alt = ["Consider a safer alternative route or destination."] if scenario["flag"] == "RED" else []
    exp_prefix = "Safe to travel" if scenario["flag"] == "GREEN" else "Travel not recommended"
    return {
        "location_id": scenario["location_id"],
        "flag": scenario["flag"],
        "risk_score": 0.2 if scenario["flag"] == "GREEN" else 0.85,
        "explanation": f"{exp_prefix} — crime/incident history levels are within normal range (score: 20.0%, source: GNews travel alerts + location geocoding (OpenStreetMap)).",
        "components": {"structural": 0.10, "situational": 0.20, "environmental": 0.05},
        "alternatives": alt,
        "blockchain_ref": "0x" + "c" * 64,
        "timestamp": time.time(),
        "response_ms": 115.0,
    }


@pytest.mark.asyncio
class TestScenarioBasedEvaluation:

    @pytest.fixture(autouse=True)
    def mock_eval(self):
        async def _eval(loc_id, lat, lon):
            sc = next((s for s in SCENARIOS.values() if s["location_id"] == loc_id), SCENARIOS["S1_IDEAL"])
            return _make_eval(sc)
        with patch("app.routers.safety.flag_service.evaluate_location", side_effect=_eval):
            yield

    async def test_all_four_scenarios_return_valid_responses(self):
        """All 4 risk/sustainability profiles must return valid API responses."""
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for name, sc in SCENARIOS.items():
                resp = await client.post("/api/v1/safety/evaluate", json={
                    "location_id": sc["location_id"],
                    "latitude": sc["latitude"],
                    "longitude": sc["longitude"],
                })
                assert resp.status_code == 200, f"Scenario {name} returned {resp.status_code}"
                data = resp.json()
                assert data["flag"] in ("GREEN", "YELLOW", "RED"), f"Invalid flag in scenario {name}"

    async def test_red_flag_scenarios_suggest_alternatives(self):
        """Every RED-flag scenario must include alternative suggestions."""
        red_scenarios = {k: v for k, v in SCENARIOS.items() if v["flag"] == "RED"}
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for name, sc in red_scenarios.items():
                resp = await client.post("/api/v1/safety/evaluate", json={
                    "location_id": sc["location_id"],
                    "latitude": sc["latitude"],
                    "longitude": sc["longitude"],
                })
                data = resp.json()
                if data["flag"] == "RED":
                    has_alt = (
                        len(data.get("alternatives", [])) > 0
                        or "alternative" in data.get("explanation", "").lower()
                    )
                    assert has_alt, f"RED scenario {name} must suggest alternatives"

    async def test_all_scenarios_have_explanation(self):
        """Every scenario must have a non-empty explanation."""
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for name, sc in SCENARIOS.items():
                resp = await client.post("/api/v1/safety/evaluate", json={
                    "location_id": sc["location_id"],
                    "latitude": sc["latitude"],
                    "longitude": sc["longitude"],
                })
                assert resp.json().get("explanation"), f"Missing explanation in scenario {name}"
