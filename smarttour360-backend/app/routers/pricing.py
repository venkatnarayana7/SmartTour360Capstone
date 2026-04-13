"""
Pricing Router — Dynamic Pricing + Hidden Cost Detection.
Patent Pillar 4: Transparent pricing + weather-correlated price analysis.
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.pricing_service import PricingService
import time

router = APIRouter()
pricing_service = PricingService()


class PricingRequest(BaseModel):
    location_id: str
    latitude: float
    longitude: float


@router.post("/analyze", summary="Analyze dynamic pricing and detect hidden costs")
async def analyze_pricing(request: PricingRequest):
    """
    Fetches real-time weather via Open-Meteo, models surge pricing,
    detects hidden fees, and returns pricing fairness score + recommendation.
    """
    try:
        result = await pricing_service.analyze(
            request.location_id, request.latitude, request.longitude
        )
        return {
            "location_id": result.location_id,
            "base_price": result.base_price,
            "predicted_price_low": result.predicted_price_low,
            "predicted_price_high": result.predicted_price_high,
            "price_fairness_score": result.price_fairness_score,
            "weather_risk_level": result.weather_risk_level,
            "price_trend": result.price_trend,
            "hidden_costs": result.hidden_costs,
            "recommendation": result.recommendation,
            "timestamp": time.time(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
