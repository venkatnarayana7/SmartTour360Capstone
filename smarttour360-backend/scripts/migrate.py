"""
Database Migration Script — creates all tables in PostgreSQL.
"""
import asyncio
from app.db.postgres import engine
from app.models.db_models import Base

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("✅ Tables created successfully")

if __name__ == "__main__":
    asyncio.run(create_tables())
