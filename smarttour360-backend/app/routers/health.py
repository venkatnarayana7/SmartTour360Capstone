"""
Health Router — Full subsystem health check.
Checks: API, PostgreSQL, InfluxDB, Kafka, Blockchain.
"""
import time
from fastapi import APIRouter
from app.services.blockchain import BlockchainService
from app.services import kafka_producer
from app.db import influx

router = APIRouter()
blockchain = BlockchainService()


async def _check_postgres() -> str:
    from app.config import settings
    if "sqlite" in settings.POSTGRES_URL:
        return "healthy (local sqlite)"
    
    try:
        import asyncpg
        conn = await asyncpg.connect(
            dsn=settings.POSTGRES_URL.replace("postgresql+asyncpg", "postgresql"),
            timeout=2,
        )
        await conn.close()
        return "healthy"
    except Exception:
        return "unhealthy"


@router.get("", summary="Full system health check")
async def health_check():
    postgres_status = await _check_postgres()
    influx_status = influx.health_check()
    kafka_status = kafka_producer.health()
    blockchain_status = blockchain.health()

    checks = {
        "api":        "healthy",
        "postgres":   postgres_status,
        "influxdb":   influx_status,
        "kafka":      kafka_status,
        "blockchain": blockchain_status,
    }
    
    healthy_states = ("healthy", "healthy (local sqlite)", "healthy (mocked)", "unavailable (dev mode)")
    overall = "healthy" if all(v in healthy_states for v in checks.values()) else "degraded"
    
    return {"status": overall, "checks": checks, "timestamp": time.time()}
