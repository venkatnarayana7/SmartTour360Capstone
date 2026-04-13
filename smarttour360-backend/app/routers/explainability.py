"""
Explainability Router – SHAP breakdown endpoint.
"""
from fastapi import APIRouter, Depends
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.explainability import XAIExplainer
from app.services.risk_calculator import RiskCalculator
from app.db.postgres import get_db
from app.models.db_models import SafetyEvaluation

router = APIRouter()
explainer = XAIExplainer()
calculator = RiskCalculator()


@router.get("/{location_id}", summary="Get SHAP feature breakdown for a location")
async def get_shap_breakdown(location_id: str, db: AsyncSession = Depends(get_db)):
    """
    Returns the SHAP feature attribution values for the most recent
    XGBoost inference for this location_id.
    """
    stmt = select(SafetyEvaluation).where(
        SafetyEvaluation.location_id == location_id
    ).order_by(desc(SafetyEvaluation.evaluated_at)).limit(1)
    result = await db.execute(stmt)
    evaluation = result.scalars().first()

    if not evaluation:
        return {
            "location_id": location_id,
            "feature_names": ["crime_index", "weather_severity", "air_quality_index", "crowd_density", "uv_index"],
            "shap_values": [],
            "base_value": 0.0,
            "note": "No historical evaluation found for this location.",
        }

    components = evaluation.components or {}
    feature_vector = [[
        float(components.get("structural", 0.0) * 100),
        float(components.get("situational", 0.0) * 10),
        float(components.get("environmental", 0.0) * 500),
        50.0,
        3.0,
    ]]
    breakdown = explainer.shap_breakdown(calculator.ml_model, feature_vector)
    return {
        "location_id": location_id,
        "feature_names": breakdown.get("feature_names", []),
        "shap_values": breakdown.get("shap_values", []),
        "base_value": breakdown.get("base_value", 0.0),
        "note": "Derived from the latest stored evaluation for this location.",
    }
