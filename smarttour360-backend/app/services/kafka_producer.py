"""
Kafka Producer — IoT edge node event publishing.
Topics: weather, environment, crowd, safety alerts, booking events.
"""
import json
import hashlib
import time
from app.config import settings

_producer = None
_KAFKA_AVAILABLE = None

def _get_producer():
    global _producer, _KAFKA_AVAILABLE
    if _producer is not None:
        return _producer
    if _KAFKA_AVAILABLE is False:
        return None
        
    try:
        from kafka import KafkaProducer as _KafkaProducer
        _producer = _KafkaProducer(
            bootstrap_servers=[settings.KAFKA_BOOTSTRAP],
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
            acks="all",
            retries=5,
            linger_ms=10,
        )
        _KAFKA_AVAILABLE = True
        return _producer
    except Exception:
        _KAFKA_AVAILABLE = False
        return None

TOPICS = {
    "weather": "smarttour.sensor.weather",
    "environment": "smarttour.sensor.environment",
    "crowd": "smarttour.sensor.crowd",
    "safety": "smarttour.alerts.safety",
    "booking": "smarttour.booking.events",
}


def publish_event(topic_key: str, payload: dict) -> bool:
    """Publish an event to the given topic. Returns True if sent."""
    producer = _get_producer()
    if not producer:
        return False
        
    payload["timestamp"] = time.time()
    payload["checksum"] = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()
    topic = TOPICS.get(topic_key, topic_key)
    producer.send(topic, value=payload)
    producer.flush()
    return True


def publish_sensor_event(topic_key: str, payload: dict) -> bool:
    """Backward-compatible wrapper for sensor publishers."""
    return publish_event(topic_key, payload)


def health() -> str:
    # Attempt to lazily connect if None
    _get_producer()
    return "healthy" if _KAFKA_AVAILABLE else "unavailable (dev mode)"
