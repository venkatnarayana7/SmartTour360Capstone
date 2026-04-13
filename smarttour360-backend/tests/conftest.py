"""
conftest.py — shared pytest fixtures.
"""
import pytest
from unittest.mock import AsyncMock


@pytest.fixture
def mock_fetch_signals():
    """Returns a mock ingestion payload with safe (GREEN) data."""
    return {
        "crime_data": {"incidents_per_1000": 10, "location_id": "FIXTURE-01", "alert_count": 1},
        "weather_data": {"weather_severity_index": 2},
        "eco_data": {"air_quality_index": 30},
    }
