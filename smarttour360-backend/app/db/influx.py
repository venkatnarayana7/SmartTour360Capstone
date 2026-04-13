"""
InfluxDB client for IoT time-series sensor data.
Retention: 30d raw → 1y downsampled (1hr aggregates).
"""
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from app.config import settings

_client = InfluxDBClient(
    url=settings.INFLUX_URL,
    token=settings.INFLUX_TOKEN,
    org=settings.INFLUX_ORG,
    timeout=200
)
_write_api = _client.write_api(write_options=SYNCHRONOUS)


def write_sensor_reading(device_id: str, location_id: str, data: dict) -> None:
    """Write IoT sensor data to InfluxDB time-series store."""
    point = (
        Point("sensor_readings")
        .tag("device_id", device_id)
        .tag("location_id", location_id)
        .tag("sensor_type", data.get("type", "unknown"))
        .field("temperature", float(data.get("temperature", 0)))
        .field("air_quality_index", float(data.get("aqi", 0)))
        .field("crowd_density", int(data.get("crowd", 0)))
        .field("wind_speed", float(data.get("wind_speed", 0)))
        .field("uv_index", float(data.get("uv_index", 0)))
        .field("humidity", float(data.get("humidity", 0)))
    )
    _write_api.write(bucket=settings.INFLUX_BUCKET, record=point)


def health_check() -> str:
    """Return 'healthy' if InfluxDB is reachable, else 'unhealthy'."""
    if "mock" in settings.INFLUX_URL:
        return "unavailable (dev mode)"
    try:
        ready = _client.ping()
        return "healthy" if ready else "unhealthy"
    except Exception:
        return "unhealthy"
