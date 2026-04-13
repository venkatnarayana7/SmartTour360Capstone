"""
Kafka Consumer — subscribes to IoT sensor topics and routes to risk calculator.
Runs as a background worker process separate from the FastAPI server.
Start with: python -m app.services.kafka_consumer
"""
import json
import logging
from app.config import settings
from app.services.risk_calculator import RiskCalculator

logger = logging.getLogger(__name__)
_calculator = RiskCalculator()


def run_consumer():
    """Consume sensor events and process them through the risk engine."""
    try:
        from kafka import KafkaConsumer
        consumer = KafkaConsumer(
            "smarttour.sensor.weather",
            "smarttour.sensor.environment",
            bootstrap_servers=[settings.KAFKA_BOOTSTRAP],
            group_id="safety-processor-group",
            auto_offset_reset="earliest",
            value_deserializer=lambda m: json.loads(m.decode("utf-8")),
        )
        logger.info("Kafka consumer started — listening on weather + environment topics")
        for message in consumer:
            _process_sensor_payload(message.value)
    except Exception as e:
        logger.warning(f"Kafka consumer unavailable (dev mode): {e}")


def _process_sensor_payload(payload: dict):
    """Route incoming sensor data through the risk calculator."""
    try:
        location_id = payload.get("location_id", "unknown")
        _calculator.calculate(
            crime_data={},
            weather_data=payload if payload.get("type") == "weather" else {},
            eco_data=payload if payload.get("type") == "environment" else {},
            location_id=location_id,
        )
        logger.debug(f"Processed sensor event for {location_id}")
    except Exception as e:
        logger.error(f"Error processing sensor payload: {e}")


if __name__ == "__main__":
    run_consumer()
