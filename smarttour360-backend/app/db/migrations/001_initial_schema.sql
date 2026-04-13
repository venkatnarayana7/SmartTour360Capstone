-- SmartTour360 PostgreSQL Schema
-- Run via: alembic upgrade head

-- Users (pseudonymized — no PII stored directly)
CREATE TABLE IF NOT EXISTS users (
    id           UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pseudonym    VARCHAR(64)  UNIQUE NOT NULL,
    region_code  CHAR(3),
    risk_profile JSONB,
    created_at   TIMESTAMPTZ DEFAULT NOW()
);

-- Safety Evaluations
CREATE TABLE IF NOT EXISTS safety_evaluations (
    id               UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id      VARCHAR(128) NOT NULL,
    flag             VARCHAR(10)  CHECK (flag IN ('GREEN','YELLOW','RED')),
    risk_score       NUMERIC(6,4),
    components       JSONB,
    explanation      TEXT,
    blockchain_hash  VARCHAR(66),
    evaluated_at     TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX IF NOT EXISTS idx_safety_location ON safety_evaluations(location_id);
CREATE INDEX IF NOT EXISTS idx_safety_flag     ON safety_evaluations(flag);

-- Booking Events (with user acknowledgement)
CREATE TABLE IF NOT EXISTS booking_events (
    id                  UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    booking_id          VARCHAR(64)  UNIQUE NOT NULL,
    user_pseudonym      VARCHAR(64)  REFERENCES users(pseudonym),
    location_id         VARCHAR(128),
    booking_hash        VARCHAR(66),
    safety_flag         VARCHAR(10),
    price_offered       NUMERIC(10,2),
    acknowledged        BOOLEAN DEFAULT FALSE,
    blockchain_ack_ref  VARCHAR(66),
    booked_at           TIMESTAMPTZ DEFAULT NOW()
);

-- Incident Logs
CREATE TABLE IF NOT EXISTS incident_logs (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id VARCHAR(128),
    type        VARCHAR(64),
    severity    SMALLINT CHECK (severity BETWEEN 1 AND 10),
    source      VARCHAR(128),
    reported_at TIMESTAMPTZ
);
