"""
GPS / location request model with WGS84 validation.
Coordinates precision capped to 6 decimal places (~0.1m) to prevent fingerprinting.
"""
import math
from pydantic import BaseModel, Field, field_validator


class LocationRequest(BaseModel):
    location_id: str
    latitude: float = Field(..., ge=-90.0, le=90.0, description="WGS84 latitude")
    longitude: float = Field(..., ge=-180.0, le=180.0, description="WGS84 longitude")
    accuracy_m: float = Field(default=50.0, description="GPS accuracy radius in metres")
    source: str = Field(default="gps", description="gps | ip | manual")

    @field_validator("latitude", "longitude")
    @classmethod
    def coordinates_must_be_finite(cls, v: float) -> float:
        if not math.isfinite(v):
            raise ValueError("Coordinate must be a finite number")
        return round(v, 6)  # Cap precision to ~0.1m — prevent fingerprinting
