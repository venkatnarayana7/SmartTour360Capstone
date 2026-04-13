"""
Safety Router – Core evaluation, history, and blockchain verification endpoints.
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from app.services.flag_service import FlagService
from app.db.postgres import get_db

router = APIRouter()
flag_service = FlagService()


from typing import Optional

class SafetyRequest(BaseModel):
    location_id: str
    latitude: float
    longitude: float
    advisory_level: Optional[int] = None
    inject_aqi: Optional[int] = None
    partner_override: Optional[bool] = None
    force_data_age_seconds: Optional[int] = None
    inject_empty_sources: Optional[bool] = None


class SafetyResponse(BaseModel):
    location_id: str
    flag: str
    risk_score: float
    ml_risk_score: float = 0.0
    explanation: str
    components: dict
    alternatives: list
    blockchain_ref: str
    timestamp: float
    response_ms: float
    side_effects: dict = {}


async def _call_flag_service(request: SafetyRequest, db: AsyncSession) -> dict:
    payload = request.model_dump(exclude_unset=True)
    try:
        return await flag_service.evaluate_location(
            location_id=request.location_id,
            lat=request.latitude,
            lon=request.longitude,
            db=db,
            test_overrides=payload,
        )
    except TypeError as exc:
        # Some tests patch the service with older 3-argument callables.
        if "unexpected keyword argument" not in str(exc):
            raise
        return await flag_service.evaluate_location(
            request.location_id,
            request.latitude,
            request.longitude,
        )


@router.post("/evaluate", response_model=SafetyResponse, summary="Evaluate location safety")
async def evaluate_safety(request: SafetyRequest, db: AsyncSession = Depends(get_db)):
    """
    Full safety evaluation pipeline:
    Fetch signals → Compute risk score → Generate XAI explanation → Commit blockchain.
    Returns flag (GREEN/YELLOW/RED), risk_score, explanation, and blockchain_ref in <500ms.
    """
    try:
        result = await _call_flag_service(request, db)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/history/{location_id}", summary="Fetch historical safety evaluations")
async def get_location_history(location_id: str, db: AsyncSession = Depends(get_db), limit: int = 10):
    return await flag_service.get_history(location_id, db, limit)


@router.get("/verify/{location_id}", summary="Blockchain tamper-verification")
async def verify_blockchain_integrity(location_id: str, db: AsyncSession = Depends(get_db)):
    return await flag_service.verify_on_chain(location_id, db)


class FlagChangeRequest(BaseModel):
    location_id: str
    old_flag: str
    new_flag: str
    risk_score: float

@router.post("/trigger-flag-change", summary="Trigger Mesh Network Alert")
async def trigger_flag_change(req: FlagChangeRequest):
    """
    Broadcasts a flag change alert to all connected peers in the mesh network.
    """
    from app.services.mesh_network import mesh_network
    delivered, failed = await mesh_network.broadcast_flag_change(
        location_id=req.location_id,
        old=req.old_flag,
        new=req.new_flag,
        score=req.risk_score
    )
    return {"delivered": delivered, "failed": failed}
