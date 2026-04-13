import asyncio
import asyncpg
import os
from pathlib import Path

async def migrate():
    print("Connecting to PostgreSQL container...")
    dsn = os.getenv("POSTGRES_DSN", "postgresql://smarttour:smarttour@localhost:5432/smarttour")
    conn = await asyncpg.connect(
        dsn,
        timeout=10
    )
    
    print("Applying schema...")
    schema_path = Path(__file__).resolve().parent / "app" / "db" / "migrations" / "001_initial_schema.sql"
    with open(schema_path, "r", encoding="utf-8") as f:
        schema = f.read()
        
    await conn.execute(schema)
    print("Schema initialized successfully in Docker Postgres.")
    await conn.close()

if __name__ == "__main__":
    asyncio.run(migrate())
