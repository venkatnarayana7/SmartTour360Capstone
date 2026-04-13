import pytest
from unittest.mock import AsyncMock, Mock, patch

from app.services.flag_service import FlagService


@pytest.mark.asyncio
async def test_flag_service_publishes_kafka_event_for_evaluation():
    service = FlagService()
    db = AsyncMock()
    db.add = Mock()
    execute_result = Mock()
    execute_result.scalar_one_or_none.return_value = None
    db.execute.return_value = execute_result

    mock_payload = {
        "crime_data": {"incidents_per_1000": 10, "advisory_level": 1, "alert_count": 1},
        "weather_data": {"weather_severity_index": 2},
        "eco_data": {"air_quality_index": 30, "uv_index": 2},
    }

    with patch("app.services.flag_service.ingestion_service.fetch_all_signals", new=AsyncMock(return_value=mock_payload)), \
         patch.object(service.blockchain, "commit", new=AsyncMock(return_value="0xabc")), \
         patch("app.services.kafka_producer.publish_event", return_value=True) as publish_event:
        result = await service.evaluate_location("TEST-LOC", 1.0, 2.0, db)

    assert result["side_effects"]["kafka_published"] is True
    publish_event.assert_called_once()
    topic_key, payload = publish_event.call_args.args
    assert topic_key == "safety"
    assert payload["location_id"] == "TEST-LOC"


@pytest.mark.asyncio
async def test_flag_service_broadcasts_mesh_on_flag_change():
    service = FlagService()
    db = AsyncMock()
    db.add = Mock()
    execute_result = Mock()
    execute_result.scalar_one_or_none.return_value = "GREEN"
    db.execute.return_value = execute_result

    mock_payload = {
        "crime_data": {"incidents_per_1000": 90, "advisory_level": 4, "alert_count": 4},
        "weather_data": {"weather_severity_index": 8},
        "eco_data": {"air_quality_index": 200, "uv_index": 8},
    }

    with patch("app.services.flag_service.ingestion_service.fetch_all_signals", new=AsyncMock(return_value=mock_payload)), \
         patch.object(service.blockchain, "commit", new=AsyncMock(return_value="0xdef")), \
         patch("app.services.kafka_producer.publish_event", return_value=True), \
         patch("app.services.mesh_network.mesh_network.broadcast_flag_change", new=AsyncMock(return_value=(2, 0))) as broadcast:
        result = await service.evaluate_location("TEST-LOC", 1.0, 2.0, db)

    assert result["flag"] == "RED"
    assert result["side_effects"]["mesh_delivered"] == 2
    broadcast.assert_awaited_once()
