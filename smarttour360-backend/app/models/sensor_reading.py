"""
IoT Sensor Reading model.
"""
from pydantic import BaseModel
from typing import Optional


class SensorReading(BaseModel):
    device_id: str
    location_id: str
    sensor_type: str          # weather | environment | crowd
    temperature: Optional[float] = None
    humidity: Optional[float] = None
    air_quality_index: Optional[float] = None
    wind_speed: Optional[float] = None
    crowd_density: Optional[int] = None
    uv_index: Optional[float] = None
    timestamp: Optional[float] = None
