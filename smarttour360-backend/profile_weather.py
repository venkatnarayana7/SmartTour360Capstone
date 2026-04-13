import asyncio
import time
import httpx
from app.services.pricing_service import PricingService

async def profile_weather():
    pricing = PricingService()
    t0 = time.time()
    res = await pricing._get_weather_severity("GB-LON-TEST", 51.5, -0.1)
    print(f"Weather Native Took: {(time.time() - t0)*1000:.2f} ms | Result: {res}")

    t0 = time.time()
    try:
        async with httpx.AsyncClient(timeout=0.4) as client:
            resp = await client.get("https://api.open-meteo.com/v1/forecast", params={"latitude": 51.5, "longitude": -0.1, "current_weather": True})
            print(f"Direct httpx OK: {(time.time() - t0)*1000:.2f} ms")
    except Exception as e:
        print(f"Direct httpx Error: {(time.time() - t0)*1000:.2f} ms | {type(e)}")

if __name__ == "__main__":
    asyncio.run(profile_weather())
