"""
Integration Tests — Safety API (5 tests)
Uses httpx AsyncClient against the live FastAPI app (in-process, no network call).
"""
import pytest
from httpx import AsyncClient, ASGITransport
from unittest.mock import AsyncMock, patch
from app.main import app

MOCK_EVAL = {
    "location_id": "TEST-001",
    "flag": "GREEN",
    "risk_score": 0.18,
    "explanation": "Safe to travel — crime/incident history levels are within normal range (score: 18.0%, source: GNews).",
    "components": {"structural": 0.05, "situational": 0.10, "environmental": 0.04},
    "alternatives": [],
    "blockchain_ref": "0xabc123def456abc123def456abc123def456abc123def456abc123def456ab12",
    "timestamp": 1700000000.0,
    "response_ms": 145.2,
}


@pytest.mark.asyncio
class TestSafetyAPI:

    @pytest.fixture(autouse=True)
    def mock_flag_service(self):
        with patch("app.routers.safety.flag_service.evaluate_location", new_callable=AsyncMock) as m:
            m.return_value = MOCK_EVAL
            yield m

    async def test_evaluate_endpoint_returns_200(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-LAH-42", "latitude": 31.5497, "longitude": 74.3436
            })
        assert resp.status_code == 200

    async def test_response_contains_all_required_fields(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-KHI-01", "latitude": 24.8607, "longitude": 67.0011
            })
        data = resp.json()
        for field in ["flag", "risk_score", "explanation", "blockchain_ref", "components", "response_ms"]:
            assert field in data, f"Missing field: {field}"

    async def test_flag_is_valid_value(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-ISB-33", "latitude": 33.6844, "longitude": 73.0479
            })
        assert resp.json()["flag"] in ("GREEN", "YELLOW", "RED")

    async def test_explanation_is_non_empty_string(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-PES-11", "latitude": 34.0151, "longitude": 71.5249
            })
        explanation = resp.json()["explanation"]
        assert isinstance(explanation, str) and len(explanation) > 10

    async def test_blockchain_ref_is_non_empty_string(self):
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-MUL-07", "latitude": 30.1575, "longitude": 71.5249
            })
        ref = resp.json()["blockchain_ref"]
        assert isinstance(ref, str) and len(ref) >= 10
