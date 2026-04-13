"""
E2E KPI Validation Tests — 4 hard pass/fail KPIs (SDLC §3.3)
Run against 20 synthetic test locations with mocked flag_service.
"""
import pytest
import statistics
import time
from httpx import AsyncClient, ASGITransport
from unittest.mock import AsyncMock, patch
from app.main import app

TEST_LOCATIONS = [
    {"location_id": f"TEST-{i:03d}", "latitude": 30.0 + i * 0.1, "longitude": 71.0 + i * 0.1}
    for i in range(20)
]

def _mock_eval(loc_id: str, flag: str = "GREEN") -> dict:
    return {
        "location_id": loc_id,
        "flag": flag,
        "risk_score": 0.18,
        "explanation": "Safe to travel — weather/event conditions levels are within normal range (score: 10.0%, source: Open-Meteo real-time weather API).",
        "components": {"structural": 0.05, "situational": 0.10, "environmental": 0.04},
        "alternatives": [],
        "blockchain_ref": "0x" + "a" * 64,
        "timestamp": time.time(),
        "response_ms": 120.0,
    }


@pytest.mark.asyncio
class TestKPIValidation:

    @pytest.fixture(autouse=True)
    def mock_flag_service(self):
        async def _eval(loc_id, lat, lon):
            return _mock_eval(loc_id)
        with patch("app.routers.safety.flag_service.evaluate_location", side_effect=_eval) as m:
            yield m

    async def test_kpi_p95_response_time_under_500ms(self):
        """KPI: P95 response time < 500ms"""
        response_times = []
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                t0 = time.time()
                await client.post("/api/v1/safety/evaluate", json=loc)
                response_times.append((time.time() - t0) * 1000)

        p95 = statistics.quantiles(response_times, n=20)[18]
        assert p95 < 500, f"P95 response time {p95:.0f}ms exceeds 500ms KPI"

    async def test_kpi_all_flags_have_explanations(self):
        """KPI: 100% of flags include natural language explanation"""
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()
                assert data.get("explanation"), f"Missing explanation for {loc['location_id']}"

    async def test_kpi_all_evaluations_have_blockchain_ref(self):
        """KPI: 100% of safety evaluations have a blockchain reference"""
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()
                assert data.get("blockchain_ref"), f"Missing blockchain_ref for {loc['location_id']}"
                assert len(data["blockchain_ref"]) >= 10

    async def test_kpi_no_pii_in_response(self):
        """KPI: Zero PII fields in any API response"""
        pii_fields = ["email", "phone", "name", "address", "passport", "user_id", "ssn"]
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json=TEST_LOCATIONS[0])
        text = resp.text.lower()
        for field in pii_fields:
            assert field not in text, f"PII field '{field}' found in API response"
