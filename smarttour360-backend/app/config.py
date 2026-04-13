"""
SmartTour360 Backend — Configuration
All settings loaded from environment variables / .env file.
"""
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # App
    APP_ENV: str = "development"
    API_VERSION: str = "v1"
    SECRET_KEY: str = "change-me"
    PSEUDONYM_SECRET_KEY: str = "change-me-pseudo"
    MESH_SECRET_KEY: str = "super-secure-mesh-key"

    # PostgreSQL
    POSTGRES_URL: str = "postgresql+asyncpg://smarttour:password@localhost:5432/smarttour"

    # InfluxDB
    INFLUX_URL: str = "http://localhost:8086"
    INFLUX_TOKEN: str = "token"
    INFLUX_ORG: str = "smarttour"
    INFLUX_BUCKET: str = "smarttour"

    # Kafka
    KAFKA_BOOTSTRAP: str = "localhost:9092"

    # Blockchain
    ETH_NODE_URL: str = "http://localhost:8545"
    CONTRACT_ADDRESS: str = "0x0000000000000000000000000000000000000000"
    WALLET_PRIVATE_KEY: str = "0x0000000000000000000000000000000000000000000000000000000000000001"

    # External APIs — free public APIs (no key needed for most)
    GNEWS_API_KEY: str = ""       # https://gnews.io (free tier)
    OPENUV_API_KEY: str = ""      # https://www.openuv.io (free tier)
    
    # Amadeus - Real flight pricing and emissions API
    AMADEUS_API_KEY: str = ""
    AMADEUS_API_SECRET: str = ""

    # ML
    MODEL_PATH: str = "models/risk_scorer_v1.pkl"

    # Thresholds
    THRESHOLD_GREEN: float = 0.35
    THRESHOLD_RED: float = 0.70

    # KPIs
    MAX_RESPONSE_TIME_MS: int = 500

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
