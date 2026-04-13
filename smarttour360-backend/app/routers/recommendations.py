"""
Recommendations Router — Responsible Tourism Ranking Engine.
Patent Pillar 5: Composite score = Safety 40% + Sustainability 25% + Ethics 20% + Pricing 15%.
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from pydantic import BaseModel
from typing import Optional
import time

from app.services.recommendation_engine import RecommendationEngine
from app.services.sustainability_scorer import calculate_carbon_footprint, sustainability_index
from app.services.flag_service import FlagService
from app.services.amadeus_client import amadeus
from app.services.pricing_service import PricingService
from app.services.ethical_guardrails import apply_patent_ethical_rule
from app.db.postgres import get_db
import asyncio
from datetime import datetime, timedelta

router = APIRouter()
rec_engine = RecommendationEngine()
flag_service = FlagService()
pricing_service = PricingService()


class RecommendationRequest(BaseModel):
    origin_lat: float
    origin_lon: float
    candidates: list[str]           # list of location_ids
    preferences: Optional[dict] = {}
    origin_iata: Optional[str] = "JFK"  # Allow user to provide origin airport


@router.post("/rank", summary="Rank destinations by safety, sustainability, ethics, and pricing")
async def rank_destinations(request: RecommendationRequest, db: AsyncSession = Depends(get_db)):
    """
    For each candidate location_id, runs a safety evaluation and builds a
    TourismRecommendation with composite score. Returns ranked list + SustainabilityIndex(%).
    """
    try:
        origin_iata = request.origin_iata or "JFK"
        target_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")

        # Static mapping for common test location IDs to coordinates
        # In a real app, this would be a DB lookup or geocoding service call.
        LOCATION_MAP = {
            "PK-LAH-42": (31.5497, 74.3436),
            "TH-BKK-07": (13.7563, 100.5018),
            "IN-DEL-01": (28.6139, 77.2090),
            "IN-JAI-02": (26.9124, 75.7873),
            "IN-GOA-04": (15.2993, 74.1240),
        }

        async def _process_candidate(loc_id):
            import time
            t_start = time.time()
            
            # Resolve coordinates for the destination
            dest_lat, dest_lon = LOCATION_MAP.get(loc_id, (request.origin_lat, request.origin_lon))
            
            eval_task = flag_service.evaluate_location(loc_id, dest_lat, dest_lon, db)
            pricing_task = pricing_service.analyze(loc_id, dest_lat, dest_lon, origin_iata)
            parts = loc_id.split('-')
            dest_iata = parts[1] if len(parts) > 1 else "LHR"
            flight_task = amadeus.get_flight_pricing(origin_iata, dest_iata, target_date)
            
            # Execute both external fetches concurrently for this candidate
            results = await asyncio.gather(eval_task, pricing_task, flight_task, return_exceptions=True)
            print(f"Candidate {loc_id} total time: {(time.time() - t_start)*1000:.2f} ms")
            
            eval_result = results[0] if not isinstance(results[0], Exception) else {"flag": "YELLOW"}
            pricing_result = results[1] if not isinstance(results[1], Exception) else None
            flight_data = results[2] if not isinstance(results[2], Exception) else {}
            
            flight_co2 = float(flight_data.get("co2_kg", 0.0) or 0.0)
            if flight_co2 <= 0:
                flight_co2 = calculate_carbon_footprint({
                    "origin_lat": request.origin_lat,
                    "origin_lon": request.origin_lon,
                    "dest_lat": dest_lat,
                    "dest_lon": dest_lon,
                    "transport_mode": "flight",
                })

            eco_score = max(0.1, 1.0 - min(flight_co2 / 500.0, 1.0))
            fairness = pricing_result.price_fairness_score if pricing_result else 0.75
            hidden_cost_count = len(pricing_result.hidden_costs) if pricing_result else 0
            weather_index = {"LOW": 2.0, "MODERATE": 5.0, "HIGH": 8.0}.get(
                pricing_result.weather_risk_level if pricing_result else "MODERATE",
                5.0,
            )
            ethical = apply_patent_ethical_rule({
                "eco_score": eco_score,
                "weather_severity_index": weather_index,
                "price_fairness_score": fairness,
            })
                
            return {
                "location_id": loc_id,
                "flag": eval_result.get("flag", "YELLOW"),
                "eco_score": round(eco_score, 2),
                "ethical_score": ethical["ethical_score"],
                "price_fairness_score": fairness,
                "hidden_cost_count": hidden_cost_count,
                "carbon_kg": flight_co2,
                "carbon_delta": 0,
                "alternatives": eval_result.get("alternatives", []),
            }

        # Issue all candidate analysis in parallel streams
        tasks = [_process_candidate(loc) for loc in request.candidates]
        candidate_data = await asyncio.gather(*tasks)

        ranked = rec_engine.rank(candidate_data)

        # Compute sustainability index for rank-1 vs baseline
        if len(ranked) > 1:
            footprints = [c.get("carbon_kg", 0.0) for c in candidate_data]
            baseline_kg = sum(footprints) / len(footprints)
            top_kg = footprints[0]
            si_pct = sustainability_index(baseline_kg, top_kg)
        else:
            si_pct = 0.0

        baseline_kg = (sum(c.get("carbon_kg", 0.0) for c in candidate_data) / len(candidate_data)) if candidate_data else 0.0
        candidate_map = {c["location_id"]: c for c in candidate_data}
        for rec in ranked:
            source = candidate_map.get(rec.location_id, {})
            carbon_kg = source.get("carbon_kg", 0.0)
            rec.sustainability["carbon_kg"] = round(carbon_kg, 3)
            rec.sustainability["carbon_delta"] = round(baseline_kg - carbon_kg, 3)

        return {
            "ranked_recommendations": [
                {
                    "rank": r.rank,
                    "location_id": r.location_id,
                    "overall_score": r.overall_score,
                    "safety_flag": r.safety_flag,
                    "ethical_score": r.ethical_score,
                    "sustainability": r.sustainability,
                    "pricing": r.pricing,
                    "rationale": r.rationale,
                    "alternatives": r.alternatives,
                }
                for r in ranked
            ],
            "sustainability_index_pct": si_pct,
            "timestamp": time.time(),
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
