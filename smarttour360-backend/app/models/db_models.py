"""
SQLAlchemy Models for SmartTour360.
Designed for both SQLite (local dev) and PostgreSQL (production).
"""
import uuid
from sqlalchemy import Column, String, Numeric, Text, Boolean, DateTime, ForeignKey, text, JSON
from sqlalchemy.dialects.postgresql import UUID as PG_UUID, JSONB as PG_JSONB
from sqlalchemy.orm import declarative_base
from app.db.postgres import Base

# Type mapping for SQLite compatibility
def get_uuid_type():
    # If we are using postgres, use PG_UUID, otherwise use String(36)
    # However, to keep it simple and portable for now, we use String(36) 
    # and handle generation in Python.
    return String(36)

def get_json_type():
    # JSON in SQLAlchemy 2.0 works well across backends
    return JSON

class User(Base):
    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pseudonym = Column(String(64), unique=True, nullable=False)
    region_code = Column(String(3))
    risk_profile = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"))

class SafetyEvaluation(Base):
    __tablename__ = "safety_evaluations"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    location_id = Column(String(128), nullable=False, index=True)
    flag = Column(String(10), index=True)
    risk_score = Column(Numeric(6, 4))
    ml_risk_score = Column(Numeric(6, 4))
    components = Column(JSON)
    explanation = Column(Text)
    blockchain_hash = Column(String(66))
    evaluated_at = Column(DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"))

class BookingEvent(Base):
    __tablename__ = "booking_events"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    booking_id = Column(String(64), unique=True, nullable=False)
    user_pseudonym = Column(String(64))
    location_id = Column(String(128))
    booking_hash = Column(String(66))
    safety_flag = Column(String(10))
    price_offered = Column(Numeric(10, 2))
    acknowledged = Column(Boolean, default=False)
    blockchain_ack_ref = Column(String(66))
    booked_at = Column(DateTime(timezone=True), server_default=text("CURRENT_TIMESTAMP"))

class IncidentLog(Base):
    __tablename__ = "incident_logs"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    location_id = Column(String(128))
    type = Column(String(64))
    severity = Column(Numeric(2, 0))
    source = Column(String(128))
    reported_at = Column(DateTime(timezone=True))
