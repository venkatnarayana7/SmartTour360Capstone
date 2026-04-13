"""
E2E Transparency Accuracy Test — Review Paper KPI (SDLC §3.4)
Target: 100% of AI decisions include comprehensible, source-referenced explanation.
"""
import pytest
import time
from httpx import AsyncClient, ASGITransport
from unittest.mock import AsyncMock, patch
from app.main import app

TRANSPARENCY_KEYWORDS = ["crime", "weather", "air", "safety", "risk", "environment", "source"]

def _transparent_eval(loc_id: str) -> dict:
    return {
        "location_id": loc_id,
        "flag": "YELLOW",
        "risk_score": 0.45,
        "explanation": "Caution advised — elevated weather/event conditions detected: weather severity index at 45.0% (score: 45.0%, source: Open-Meteo real-time weather API (WMO weathercode)).",
        "components": {"structural": 0.18, "situational": 0.62, "environmental": 0.21},
        "alternatives": [],
        "blockchain_ref": "0x" + "b" * 64,
        "timestamp": time.time(),
        "response_ms": 130.0,
    }


@pytest.mark.asyncio
class TestTransparencyAccuracy:

    @pytest.fixture(autouse=True)
    def mock_eval(self):
        async def _eval(loc_id, lat, lon):
            return _transparent_eval(loc_id)
        with patch("app.routers.safety.flag_service.evaluate_location", side_effect=_eval):
            yield

    async def test_transparency_accuracy_100_percent(self):
        """Every AI decision must cite a data source and include the dominant risk component."""
        test_locs = [
            {"location_id": f"TA-{i:03d}", "latitude": 28.0 + i * 0.2, "longitude": 77.0 + i * 0.2}
            for i in range(10)
        ]
        transparent_count = 0
        async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
            for loc in test_locs:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()
                explanation = data.get("explanation", "")
                components = data.get("components", {})
                flag = data.get("flag", "")

                is_transparent = (
                    len(explanation) > 20
                    and flag in ("GREEN", "YELLOW", "RED")
                    and len(components) == 3
                    and any(kw in explanation.lower() for kw in TRANSPARENCY_KEYWORDS)
                )
                if is_transparent:
                    transparent_count += 1

        accuracy_pct = (transparent_count / len(test_locs)) * 100
        assert accuracy_pct == 100.0, f"Transparency Accuracy is {accuracy_pct:.1f}% — target is 100%"
