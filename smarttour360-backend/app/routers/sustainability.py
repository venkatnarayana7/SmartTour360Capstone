from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from app.services.sustainability_scorer import SustainabilityScorer

router = APIRouter()
scorer = SustainabilityScorer()

class ForecastRequest(BaseModel):
    location_id: str
    latitude: float
    longitude: float
    current_base_price: float
    historical_avg_price: float
    inject_aqi: Optional[float] = 50.0
    inject_uv_index: Optional[float] = 5.0

@router.post("/ecological-forecast", summary="Predict Ecological Degradation")
async def get_ecological_forecast(req: ForecastRequest):
    return scorer.predict_ecological_impact(
        current_price=req.current_base_price,
        historical_price=req.historical_avg_price,
        aqi=req.inject_aqi,
        uv=req.inject_uv_index
    )
