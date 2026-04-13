"""
Booking Router — Booking creation + user risk acknowledgement on blockchain.
"""
import time
import uuid
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel, Field, AliasChoices
from typing import Optional

from app.services.blockchain import BlockchainService
from app.services.ethical_guardrails import EthicalGuardrail
from app.utils.crypto import pseudonymize
from app.db.postgres import get_db
from app.models.db_models import BookingEvent

router = APIRouter()
blockchain = BlockchainService()
guardrail = EthicalGuardrail()


class AcknowledgeRequest(BaseModel):
    booking_id: str
    location_id: str
    flag_shown: str             # The safety flag the user actually saw
    acknowledged: bool
    user_id: str = Field(validation_alias=AliasChoices("user_id", "user_pseudonym"))


@router.post("/acknowledge", summary="Log user's informed consent to blockchain")
async def acknowledge_booking(request: AcknowledgeRequest, db: AsyncSession = Depends(get_db)):
    """
    Patent requirement: every user who proceeds past a RED/YELLOW flag gets
    an on-chain record of their informed consent. No PII stored — only pseudonym.
    """
    try:
        pseudonym = pseudonymize(request.user_id)

        # Ethical guardrail: cannot suppress RED flag programmatically
        ok, violations = guardrail.validate({
            "flag": request.flag_shown,
            "partner_override": False,
            "data_age_seconds": 0,
            "base_price": 100,
            "offered_price": 100,
            "safety_rank": 1,
            "revenue_rank": 1,
            "explanation_sources": ["blockchain_acknowledgement"],
        })
        if not ok:
            raise HTTPException(status_code=422, detail={"violations": violations})

        tx_hash = await blockchain.log_user_acknowledgement(
            request.booking_id,
            request.flag_shown,
            request.acknowledged,
            pseudonym,
        )

        # Persist to DB
        booking_record = BookingEvent(
            booking_id=request.booking_id,
            user_pseudonym=pseudonym,
            location_id=request.location_id,
            booking_hash=None, # TBD or if you have a separate booking hash
            safety_flag=request.flag_shown,
            price_offered=100.0, # Mock or get from request if available
            acknowledged=request.acknowledged,
            blockchain_ack_ref=tx_hash
        )
        db.add(booking_record)
        await db.commit()

        kafka_published = False
        try:
            from app.services.kafka_producer import publish_event
            kafka_published = publish_event("booking", {
                "booking_id": request.booking_id,
                "location_id": request.location_id,
                "flag_shown": request.flag_shown,
                "acknowledged": request.acknowledged,
                "blockchain_ref": tx_hash,
            })
        except Exception:
            pass

        return {
            "booking_id": request.booking_id,
            "acknowledged": request.acknowledged,
            "blockchain_ref": tx_hash,
            "timestamp": time.time(),
            "side_effects": {"kafka_published": kafka_published},
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
