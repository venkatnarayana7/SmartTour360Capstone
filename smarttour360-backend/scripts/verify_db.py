"""
Verification script for Database Persistence.
"""
import asyncio
from sqlalchemy import select
from app.db.postgres import AsyncSessionLocal
from app.models.db_models import SafetyEvaluation, BookingEvent

async def verify_persistence():
    async with AsyncSessionLocal() as db:
        print("\n--- Verifying Safety Evaluations ---")
        stmt = select(SafetyEvaluation).limit(5)
        result = await db.execute(stmt)
        evs = result.scalars().all()
        print(f"Total Evaluations: {len(evs)}")
        for ev in evs:
            print(f"- {ev.location_id}: {ev.flag} (Risk: {ev.risk_score}, ML: {ev.ml_risk_score})")

        print("\n--- Verifying Booking Events ---")
        stmt = select(BookingEvent).limit(5)
        result = await db.execute(stmt)
        bevs = result.scalars().all()
        print(f"Total Bookings: {len(bevs)}")
        for bev in bevs:
            print(f"- {bev.booking_id}: Ack={bev.acknowledged}, Flag={bev.safety_flag}")

if __name__ == "__main__":
    asyncio.run(verify_persistence())
