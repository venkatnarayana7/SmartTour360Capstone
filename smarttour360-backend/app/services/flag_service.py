"""
Flag Service — Orchestrator for the full safety evaluation pipeline.
Flow: fetch signals → calculate risk → generate explanation → commit blockchain → return payload.
"""
import time
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from app.services.ingestion_service import IngestionService
from app.services.risk_calculator import RiskCalculator
from app.services.explainability import XAIExplainer
from app.services.blockchain import BlockchainService
from app.services.ethical_guardrails import EthicalGuardrail
from app.models.db_models import SafetyEvaluation

ingestion_service = IngestionService()


class FlagService:
    def __init__(self):
        self.calculator = RiskCalculator()
        self.explainer = XAIExplainer()
        self.blockchain = BlockchainService()
        self.guardrail = EthicalGuardrail()

    async def evaluate_location(self, location_id: str, lat: float, lon: float, db: AsyncSession, test_overrides: dict = None) -> dict:
        """
        Full evaluation pipeline. Returns the final API response dict.
        """
        t0 = time.time()
        test_overrides = test_overrides or {}
        previous_flag = None

        latest_stmt = select(SafetyEvaluation.flag).where(
            SafetyEvaluation.location_id == location_id
        ).order_by(desc(SafetyEvaluation.evaluated_at)).limit(1)
        latest_result = await db.execute(latest_stmt)
        previous_flag = latest_result.scalar_one_or_none()

        raw_data = await ingestion_service.fetch_all_signals(location_id, lat, lon)

        crime_data = raw_data.get("crime_data", {})
        weather_data = raw_data.get("weather_data", {})
        eco_data = raw_data.get("eco_data", {})

        if "advisory_level" in test_overrides:
            lvl = test_overrides["advisory_level"]
            crime_data["advisory_level"] = lvl
            crime_data["advisory_incidents"] = lvl
            boost_map = {1: 0.05, 2: 0.25, 3: 0.55, 4: 0.85}
            crime_data["situational_threat_boost"] = boost_map.get(lvl, 0.0)

        if "inject_aqi" in test_overrides:
            eco_data["air_quality_index"] = test_overrides["inject_aqi"]

        payload = self.calculator.calculate(
            crime_data=crime_data,
            weather_data=weather_data,
            eco_data=eco_data,
            location_id=location_id,
        )

        explanation = self.explainer.generate(payload)
        passed, violations = self.guardrail.validate({
            "flag": payload.flag,
            "partner_override": test_overrides.get("partner_override", False),
            "data_age_seconds": test_overrides.get("force_data_age_seconds", 0),
            "base_price": 100,
            "offered_price": 100,
            "safety_rank": 1,
            "revenue_rank": 1,
            "explanation_sources": [] if test_overrides.get("inject_empty_sources") else ["risk_pipeline"],
        })
        if not passed:
            raise ValueError(f"Ethical guardrail violation(s): {', '.join(violations)}")

        tx_hash = await self.blockchain.commit(payload)

        # 1. Persist to DB first
        evaluation_record = SafetyEvaluation(
            location_id=payload.location_id,
            flag=payload.flag,
            risk_score=payload.risk_score,
            ml_risk_score=payload.ml_risk_score,
            components=payload.components,
            explanation=explanation,
            blockchain_hash=tx_hash
        )
        db.add(evaluation_record)
        # Session commit is handled by the get_db generator, but we can call it explicitly
        # if we want to ensure it's saved before any further side-effects.
        await db.commit()

        # 2. Side-effects for real-time downstream consumers.
        side_effects = {
            "kafka_published": False,
            "mesh_delivered": 0,
            "mesh_failed": 0,
        }
        try:
            from app.services.kafka_producer import publish_event
            side_effects["kafka_published"] = publish_event("safety", {
                "location_id": payload.location_id,
                "flag": payload.flag,
                "risk_score": payload.risk_score,
                "ml_risk_score": payload.ml_risk_score,
                "components": payload.components,
                "blockchain_ref": tx_hash,
            })
        except Exception:
            pass

        if previous_flag and previous_flag != payload.flag:
            try:
                from app.services.mesh_network import mesh_network
                delivered, failed = await mesh_network.broadcast_flag_change(
                    location_id=payload.location_id,
                    old=previous_flag,
                    new=payload.flag,
                    score=payload.risk_score,
                )
                side_effects["mesh_delivered"] = delivered
                side_effects["mesh_failed"] = failed
            except Exception:
                pass

        return {
            "location_id": payload.location_id,
            "flag": payload.flag,
            "risk_score": payload.risk_score,
            "ml_risk_score": payload.ml_risk_score,
            "explanation": explanation,
            "components": payload.components,
            "alternatives": payload.alternatives,
            "blockchain_ref": tx_hash,
            "timestamp": payload.timestamp,
            "response_ms": round((time.time() - t0) * 1000, 2),
            "side_effects": side_effects,
        }

    async def get_history(self, location_id: str, db: AsyncSession, limit: int = 10) -> dict:
        """Fetch historical safety evaluations from PostgreSQL."""
        stmt = select(SafetyEvaluation).where(
            SafetyEvaluation.location_id == location_id
        ).order_by(desc(SafetyEvaluation.evaluated_at)).limit(limit)
        
        result = await db.execute(stmt)
        evaluations = result.scalars().all()
        
        history = [
            {
                "id": str(ev.id),
                "flag": ev.flag,
                "risk_score": float(ev.risk_score),
                "explanation": ev.explanation,
                "evaluated_at": ev.evaluated_at.isoformat(),
                "blockchain_ref": ev.blockchain_hash
            }
            for ev in evaluations
        ]
        
        return {
            "location_id": location_id,
            "history": history,
            "total": len(history)
        }

    async def verify_on_chain(self, location_id: str, db: AsyncSession) -> dict:
        """Verify the on-chain hash matches the local record."""
        # 1. Fetch latest record from DB
        stmt = select(SafetyEvaluation).where(
            SafetyEvaluation.location_id == location_id
        ).order_by(desc(SafetyEvaluation.evaluated_at)).limit(1)
        
        result = await db.execute(stmt)
        record = result.scalars().first()
        
        if not record:
            return {"status": "error", "message": "No local record found for this location."}

        # 2. Fetch on-chain data
        chain_data = await self.blockchain.verify_location(location_id, record.blockchain_hash)

        # 3. Compare
        on_chain_hash = chain_data.get("on_chain_hash")
        is_valid = bool(chain_data.get("verified")) and record.blockchain_hash == on_chain_hash

        return {
            "location_id": location_id,
            "local_hash": record.blockchain_hash,
            "on_chain_hash": on_chain_hash,
            "is_valid": is_valid,
            "verified": is_valid,
            "tamper_detected": not is_valid,
            "evaluated_at": record.evaluated_at.isoformat()
        }
