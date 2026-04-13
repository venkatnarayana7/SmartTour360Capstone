import asyncio
import time
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from app.services.flag_service import FlagService
from app.services.pricing_service import PricingService
from app.services.amadeus_client import amadeus
from app.config import settings

async def profile_services():
    flag = FlagService()
    pricing = PricingService()
    engine = create_async_engine(settings.POSTGRES_URL, echo=False)
    SessionLocal = async_sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)
    
    # 1. Profile Pricing Service
    t0 = time.time()
    await pricing.analyze("JFK-LHR-01", 51.5, -0.1)
    print(f"Pricing natively took: {(time.time() - t0)*1000:.2f} ms")
    
    # 2. Profile Flag Service single run
    async with SessionLocal() as db:
        t0 = time.time()
        await flag.evaluate_location("TH-BKK-01", 40.7, -74.0, db)
        print(f"FlagService natively took: {(time.time() - t0)*1000:.2f} ms")
    
    # 3. Profile Amadeus natively
    t0 = time.time()
    await amadeus.get_flight_pricing("JFK", "LHR", "2026-10-10")
    print(f"Amadeus natively took: {(time.time() - t0)*1000:.2f} ms")
    await engine.dispose()

if __name__ == "__main__":
    asyncio.run(profile_services())
