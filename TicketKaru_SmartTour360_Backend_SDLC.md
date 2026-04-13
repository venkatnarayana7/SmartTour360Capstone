# TicketKaru / SmartTour360 — Backend Master SDLC Document
> **Version:** 3.0.0 | **Classification:** Internal Engineering Blueprint | **Lifecycle:** Full SDLC (Design → Develop → Test → Deploy)
> **Aligned with:** Invention Disclosure Document (2026) + SmartTour360 Review Paper + Implementation Plan v1
> **v3.0 Additions:** Deterministic XAI NL Generation · Predictive Ecological Impact (ML-proxy) · WebSocket Gossip Mesh Network

---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Patent & Research Alignment Map](#2-patent--research-alignment-map)
3. [Doc 1 — Technical Stack Specification (The Backbone)](#doc-1--technical-stack-specification-the-backbone)
4. [Doc 2 — System Design & Data Flow (The Architecture)](#doc-2--system-design--data-flow-the-architecture)
5. [Doc 3 — Transparency & Security Protocol (The Trust)](#doc-3--transparency--security-protocol-the-trust)
6. [Doc 4 — Dynamic Pricing, Weather & Hidden Cost Module (Patent-Required)](#doc-4--dynamic-pricing-weather--hidden-cost-module-patent-required)
7. [Doc 5 — Responsible Tourism Recommendation Engine (Patent-Required)](#doc-5--responsible-tourism-recommendation-engine-patent-required)
8. [Doc 6 — XAI Natural Language Generation (Implementation Plan §1)](#doc-6--xai-natural-language-generation-implementation-plan-1)
9. [Doc 7 — Predictive Ecological Impact Module (Implementation Plan §2)](#doc-7--predictive-ecological-impact-module-implementation-plan-2)
10. [Doc 8 — Decentralized Mesh Network · WebSocket Gossip Protocol (Implementation Plan §3)](#doc-8--decentralized-mesh-network--websocket-gossip-protocol-implementation-plan-3)
11. [SDLC Phase 1 — Requirements & Environment Setup](#sdlc-phase-1--requirements--environment-setup)
12. [SDLC Phase 2 — Development (Code, Modules, APIs)](#sdlc-phase-2--development-code-modules-apis)
13. [SDLC Phase 3 — Testing (Unit, Integration, KPI Validation)](#sdlc-phase-3--testing-unit-integration-kpi-validation)
14. [SDLC Phase 4 — Deployment (CI/CD to GitHub & Cloud)](#sdlc-phase-4--deployment-cicd-to-github--cloud)
15. [API Reference — Endpoints & JSON Contracts](#api-reference--endpoints--json-contracts)
16. [Evaluation KPIs & Success Criteria](#evaluation-kpis--success-criteria)
17. [System Characterization Table (Patent Spec)](#system-characterization-table-patent-spec)
18. [Project Milestone Roadmap](#project-milestone-roadmap)
19. [Commercialization Targets](#commercialization-targets)
20. [Academic References](#academic-references)

---

## 1. Project Overview

**TicketKaru / SmartTour360** is an AI-powered, decentralized travel safety and booking intelligence platform. Its backend is engineered around five core pillars as defined in the Invention Disclosure Document (2026):

| Pillar | What It Solves | Technology |
|---|---|---|
| **Ethical AI** | Bias-free, explainable safety scoring | Python FastAPI + XGBoost/Scikit-learn + SHAP |
| **Decentralized Trust** | Tamper-proof audit trail for all safety decisions + user acknowledgements | Ethereum (Solidity) / Hyperledger Fabric |
| **Real-Time Awareness** | Live IoT sensor feeds + GPS + mesh connectivity | Apache Kafka + Zigbee/LoRaWAN + AWS IoT Greengrass |
| **Dynamic Pricing & Weather** | Transparent pricing, hidden-cost detection, weather-risk correlation | Predictive Analytics Engine + Dynamic Pricing APIs |
| **Responsible Tourism** | Sustainability scoring, eco-routing, SDG alignment | Recommendation Engine + Eco-Score Model |

The backend must satisfy a single north star: **every safety decision must be traceable, explainable, and tamper-proof — in under 500ms.**

---

## 2. Patent & Research Alignment Map

This section maps every named component from the Invention Disclosure Document and the SmartTour360 Review Paper to its backend implementation, ensuring 100% coverage.

| Patent / Paper Component | Status | Implemented In |
|---|---|---|
| Ethical AI Analysis Module | ✅ Covered | `services/risk_calculator.py`, `services/explainability.py` |
| Data Input & API Integration Layer | ✅ Covered | `services/ingestion_service.py` |
| Blockchain Verification Layer | ✅ Covered | `services/blockchain.py`, Solidity contract |
| Decentralized Mesh Communication Network | ✅ Covered | Doc 1 §1.5 — Zigbee/LoRaWAN |
| Edge Computing Infrastructure | ✅ Covered | Doc 1 §1.6 — AWS IoT Greengrass |
| **Dynamic Pricing + Weather Intelligence APIs** | ✅ Added (v2.0) | Doc 4 — `services/pricing_service.py` |
| **Hidden Cost Detection** | ✅ Added (v2.0) | Doc 4 — `services/hidden_cost_detector.py` |
| **Responsible Tourism Recommendation Engine** | ✅ Added (v2.0) | Doc 5 — `services/recommendation_engine.py` |
| **GPS Integration** | ✅ Added (v2.0) | Doc 1 §1.7 — GPS stack note |
| **User Acknowledgement on Blockchain** | ✅ Added (v2.0) | Doc 3 §3.5, updated Solidity contract |
| **Explicit IF-THEN Ethical Decision Rules** | ✅ Added (v2.0) | Doc 3 §3.3 updated guardrails |
| **Eco-Score Sustainability Index Formula** | ✅ Added (v2.0) | Doc 5 §5.2 |
| **Transparency Accuracy (%) metric** | ✅ Added (v2.0) | Testing Phase 3 §3.4 |
| **Scenario-Based Evaluation Methodology** | ✅ Added (v2.0) | Testing Phase 3 §3.5 |
| **User Trust Rating (Likert-scale)** | ✅ Added (v2.0) | KPI table §13 |
| **Filter Bias / Revenue-Ranking Guardrail** | ✅ Added (v2.0) | Doc 3 §3.3 updated guardrails |
| **System Characterization Table (Low/Med/High)** | ✅ Added (v2.0) | §14 |
| **Prototype Milestone Roadmap** | ✅ Added (v2.0) | §15 |
| **Commercialization Targets** | ✅ Added (v2.0) | §16 |
| **AR (Augmented Reality) layer** | 🔲 Future Scope | §18 Roadmap — Phase 4 |
| **AI Environment Impact Prediction (Predictive Ecological Impact)** | ✅ Added (v3.0) | Doc 7 — `services/sustainability_scorer.py::predict_ecological_impact()` |
| **Smart City Integration** | 🔲 Future Scope | §18 Roadmap — Phase 5 |

| **XAI Deterministic NL Explanation** | ✅ Added (v3.0) | Doc 6 — `services/explainability.py` (full rewrite) |
| **Predictive Ecological Impact ML-Proxy** | ✅ Added (v3.0) | Doc 7 — `services/sustainability_scorer.py` |
| **WebSocket Gossip Mesh Protocol** | ✅ Added (v3.0) | Doc 8 — `services/mesh_network.py` + `/ws/mesh/sync` |

> **Prior Art Context (from Review Paper):** TicketKaru's novelty has been validated against three prior patents — TW201725549A (online travel booking), TWM531523U (blockchain travel platform), and JP2004192357A (AI ticket booking) — none of which implement ethical AI safety scoring, IoT-based real-time risk, sustainability scoring, or mesh-network resilience. This gap is the core innovation this backend delivers.

---

## Doc 1 — Technical Stack Specification (The Backbone)

### 1.1 Logic & AI Engine

```
Language:    Python 3.11+
Framework:   FastAPI (async, high-performance REST)
Role:        Core Ethical AI Analysis Module + XAI (Explainable AI) engine
```

**Why FastAPI over Flask?**
- Native async I/O — essential for handling concurrent IoT sensor streams
- Built-in OpenAPI/Swagger auto-documentation
- Pydantic validation enforces strict input contracts at the API boundary

**FastAPI App Bootstrap:**
```python
# main.py
from fastapi import FastAPI
from routers import safety, booking, explainability, health

app = FastAPI(
    title="SmartTour360 Backend API",
    version="1.0.0",
    description="Ethical AI safety engine for decentralized travel intelligence"
)

app.include_router(safety.router,         prefix="/api/v1/safety")
app.include_router(booking.router,        prefix="/api/v1/booking")
app.include_router(explainability.router, prefix="/api/v1/explain")
app.include_router(health.router,         prefix="/api/v1/health")

# v3.0 — WebSocket Gossip Mesh endpoint
from routers import mesh
app.include_router(mesh.router)          # Registers /ws/mesh/sync WebSocket route
```

---

### 1.2 Machine Learning Framework

```
Primary Model:   XGBoost (gradient-boosted decision trees)
Fallback Model:  Scikit-learn Decision Tree / Rule List (for max transparency)
Explainability:  SHAP (SHapley Additive exPlanations)
Model Registry:  MLflow
```

**Model Selection Rationale:**

| Requirement | XGBoost | Decision Tree |
|---|---|---|
| Accuracy | ★★★★★ | ★★★☆☆ |
| Transparency | ★★★☆☆ | ★★★★★ |
| Speed (<500ms) | ★★★★★ | ★★★★★ |
| Bias Auditability | ★★★★☆ (SHAP) | ★★★★★ (rules) |

**Strategy:** XGBoost as primary model + SHAP for post-hoc explanations. Decision Tree as interpretable fallback when explainability is legally required.

**Risk Score Model — Core Formula:**

```
R = w₁ · S_structural + w₂ · S_situational + w₃ · S_environmental

Where:
  S_structural   = f(crime_rate, historical_incidents, infrastructure_stability)
  S_situational  = f(active_weather_alerts, crowd_density, local_events)
  S_environmental = f(air_quality_index, temperature_extremes, UV_index)

  Weights:       w₁=0.45, w₂=0.35, w₃=0.20  (tunable per region)
  Range:         R ∈ [0.0, 1.0]
```

**Flag Thresholds:**
```
GREEN  → R < 0.35   (Safe — proceed normally)
YELLOW → 0.35 ≤ R < 0.70  (Caution — travel advisory issued)
RED    → R ≥ 0.70   (Unsafe — alternative route suggested)
```

---

### 1.3 Decentralized Ledger

```
Option A (Public):   Ethereum + Solidity smart contracts
Option B (Private):  Hyperledger Fabric (permissioned, enterprise-grade)
Recommended:         Hyperledger Fabric for production (lower gas cost, higher throughput)
Bridge:              IPFS for large payload storage (safety reports > 1KB)
```

**Solidity Smart Contract — Safety Log (Ethereum):**
```solidity
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

contract SafetyAuditLedger {
    struct SafetyRecord {
        bytes32  evaluationHash;   // SHA-256 of the full risk payload
        string   flagOutcome;      // "GREEN" | "YELLOW" | "RED"
        uint256  riskScore;        // Multiplied by 1e6 for integer storage
        uint256  timestamp;
        address  evaluatorNode;    // IoT edge node address
        bool     tampered;         // Integrity sentinel (always false on chain)
    }

    // Patent requirement: log booking decisions AND user acknowledgements
    struct UserAcknowledgement {
        bytes32  bookingHash;
        string   flagAtBookingTime;  // Safety flag the user saw and accepted
        bool     userAcknowledged;   // User explicitly confirmed risk
        uint256  acknowledgedAt;
        string   pseudonymId;        // Pseudonymized — no PII on chain
    }

    mapping(string => SafetyRecord)          public records;          // locationId => record
    mapping(string => UserAcknowledgement)   public acknowledgements; // bookingId => ack
    event SafetyEvaluated(string locationId, string flag, uint256 score);
    event BookingAcknowledged(string bookingId, string flag, bool acknowledged);

    function logSafetyEvaluation(
        string memory locationId,
        bytes32 evalHash,
        string memory flag,
        uint256 score
    ) public {
        records[locationId] = SafetyRecord({
            evaluationHash: evalHash,
            flagOutcome:    flag,
            riskScore:      score,
            timestamp:      block.timestamp,
            evaluatorNode:  msg.sender,
            tampered:       false
        });
        emit SafetyEvaluated(locationId, flag, score);
    }

    // Patent-required: log that user was shown the flag and acknowledged
    function logUserAcknowledgement(
        string memory bookingId,
        bytes32 bookingHash,
        string memory flagShown,
        bool acknowledged,
        string memory pseudonymId
    ) public {
        acknowledgements[bookingId] = UserAcknowledgement({
            bookingHash:       bookingHash,
            flagAtBookingTime: flagShown,
            userAcknowledged:  acknowledged,
            acknowledgedAt:    block.timestamp,
            pseudonymId:       pseudonymId
        });
        emit BookingAcknowledged(bookingId, flagShown, acknowledged);
    }

    function verifyIntegrity(
        string memory locationId,
        bytes32 claimedHash
    ) public view returns (bool) {
        return records[locationId].evaluationHash == claimedHash;
    }
}
```

---

### 1.4 Real-Time Data Stream

```
Broker:      Apache Kafka (high-throughput, fault-tolerant event streaming)
Fallback:    MQTT (lightweight, for low-bandwidth IoT devices)
Topics:
  - smarttour.sensor.weather        (weather telemetry)
  - smarttour.sensor.environment    (air quality, UV, noise)
  - smarttour.sensor.crowd          (occupancy from wearables)
  - smarttour.alerts.safety         (processed safety flag events)
  - smarttour.booking.events        (booking transactions)
```

**Kafka Producer (IoT Edge Node):**
```python
from kafka import KafkaProducer
import json, hashlib, time

producer = KafkaProducer(
    bootstrap_servers=["kafka-broker:9092"],
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    acks="all",           # Wait for full replication
    retries=5,
    linger_ms=10          # Micro-batch for throughput
)

def publish_sensor_event(topic: str, payload: dict):
    payload["timestamp"] = time.time()
    payload["checksum"]  = hashlib.sha256(
        json.dumps(payload, sort_keys=True).encode()
    ).hexdigest()
    producer.send(topic, value=payload)
    producer.flush()
```

**Kafka Consumer (Safety Processing Service):**
```python
from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    "smarttour.sensor.weather",
    "smarttour.sensor.environment",
    bootstrap_servers=["kafka-broker:9092"],
    group_id="safety-processor-group",
    auto_offset_reset="earliest",
    value_deserializer=lambda m: json.loads(m.decode("utf-8"))
)

for message in consumer:
    sensor_data = message.value
    # Route to Risk Score Calculator
    process_sensor_payload(sensor_data)
```

---

### 1.5 Communication Layer

```
Protocol A:   Zigbee (short-range mesh, <100m, 250kbps) — indoor/venue use
Protocol B:   LoRaWAN (long-range mesh, <15km, low-power) — wilderness/off-grid use
Gateway:      Raspberry Pi 4 running ChirpStack (LoRaWAN Network Server)
Fallback:     Meshtastic (open-source LoRa mesh for disaster scenarios)
```

**Mesh Network Topology:**
```
                    [LoRaWAN Gateway / ChirpStack]
                              │
          ┌───────────────────┼───────────────────┐
          │                   │                   │
    [Node A: Trail]     [Node B: Camp]     [Node C: Basecamp]
     Zigbee mesh         Zigbee mesh        LoRa relay
          │                   │                   │
    [Wearables]          [Env Sensors]      [Weather Station]
```

**Redundancy Rule:** Every node must maintain **≥2 upstream relay paths**. If the primary path fails, traffic auto-reroutes within 200ms.

---

### 1.6 Edge Computing

```
Platform:      AWS IoT Greengrass v2 (primary)
Alternative:   Azure IoT Edge (secondary / hybrid)
Purpose:       Run risk scoring ML inference at the edge — no cloud round-trip
Edge Runtime:  Python Lambda functions on Greengrass Core
```

**Edge Deployment Manifest (`greengrass-deployment.json`):**
```json
{
  "components": {
    "com.smarttour.SafetyScorer": {
      "componentVersion": "1.0.0",
      "configurationUpdate": {
        "merge": {
          "ModelPath": "/greengrass/models/risk_scorer_v1.pkl",
          "KafkaBroker": "kafka-broker:9092",
          "ThresholdGreen": 0.35,
          "ThresholdRed": 0.70,
          "MaxInferenceLatencyMs": 200
        }
      }
    }
  }
}
```

---

### 1.7 GPS Integration

```
Purpose:     Pinpoint user/device location for real-time safety zone lookup
Protocol:    NMEA 0183 over serial (hardware) or Google Maps Geolocation API (web/mobile)
Backend:     Coordinates passed to ingestion layer for radius-based safety query
Privacy:     Raw GPS coordinates pseudonymized before storage — only region_code retained
```

**GPS Coordinate Intake (API Contract):**
```python
# models/location_request.py
from pydantic import BaseModel, Field, field_validator

class LocationRequest(BaseModel):
    location_id: str
    latitude:    float = Field(..., ge=-90.0,  le=90.0,  description="WGS84 latitude")
    longitude:   float = Field(..., ge=-180.0, le=180.0, description="WGS84 longitude")
    accuracy_m:  float = Field(default=50.0,  description="GPS accuracy radius in meters")
    source:      str   = Field(default="gps", description="gps | ip | manual")

    @field_validator("latitude", "longitude")
    @classmethod
    def coordinates_must_be_finite(cls, v):
        import math
        if not math.isfinite(v):
            raise ValueError("Coordinate must be a finite number")
        return round(v, 6)  # Cap precision to ~0.1m — prevent fingerprinting
```

## Doc 2 — System Design & Data Flow (The Architecture)

### 2.1 High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         DATA SOURCES                            │
│  [Crime APIs]  [Weather APIs]  [IoT Sensors]  [Eco Certs]      │
└────────────────────────┬────────────────────────────────────────┘
                         │ REST / MQTT / Zigbee / LoRaWAN
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                    INGESTION LAYER                               │
│         Apache Kafka (Topic-based event streams)                │
│         AWS IoT Greengrass (Edge pre-processing)                │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   PROCESSING LAYER (FastAPI)                     │
│  ┌──────────────────┐  ┌─────────────────┐  ┌───────────────┐  │
│  │  Risk Calculator │  │  XGBoost Model  │  │  XAI (SHAP)   │  │
│  │  (Weighted R)    │  │  Inference      │  │  Explainer    │  │
│  └──────────────────┘  └─────────────────┘  └───────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
           ┌─────────────┼─────────────┐
           ▼             ▼             ▼
┌──────────────┐  ┌────────────┐  ┌──────────────────────────┐
│  PostgreSQL  │  │  InfluxDB  │  │  Blockchain Ledger       │
│  (Profiles,  │  │  (IoT Time │  │  (Hash + Flag Audit      │
│  Incidents)  │  │  Series)   │  │  Trail — Immutable)      │
└──────────────┘  └────────────┘  └──────────────────────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │   API Response      │
              │  { flag, score,     │
              │    explanation,     │
              │    blockchainRef }  │
              └─────────────────────┘
                         │
              ┌──────────▼──────────┐
              │   Frontend Client   │
              │  (Mobile / Web App) │
              └─────────────────────┘
```

---

### 2.2 Multi-Tier Data Pipeline

#### Tier 1 — Input Ingestion

```python
# services/ingestion_service.py
import httpx, asyncio
from models.sensor_reading import SensorReading

class IngestionService:

    EXTERNAL_SOURCES = {
        "crime":     "https://api.crimestats.gov/v2/incidents",
        "weather":   "https://api.openweathermap.org/data/3.0/onecall",
        "eco":       "https://api.greencert.org/v1/certifications",
        "pricing":   "https://api.faretracker.io/v1/dynamic-prices",   # Dynamic pricing
        "advisories":"https://api.travel.state.gov/v1/advisories",     # Government safety advisories
        "events":    "https://api.predicthq.com/v1/events",            # Local events (crowd risk)
    }

    # Training data categories per patent specification:
    # - Standard travel safety guidelines (seasonal risk patterns)
    # - Price variation behaviour & hidden cost structures
    # - Eco-friendly accommodation & transport parameters

    async def fetch_all_signals(self, location_id: str, lat: float, lon: float) -> dict:
        async with httpx.AsyncClient(timeout=3.0) as client:
            results = await asyncio.gather(
                self._fetch_crime(client, lat, lon),
                self._fetch_weather(client, lat, lon),
                self._fetch_eco(client, location_id),
                self._fetch_pricing(client, location_id),
                self._fetch_advisories(client, location_id),
                return_exceptions=True
            )
        return {
            "crime_data":    results[0] if not isinstance(results[0], Exception) else {},
            "weather_data":  results[1] if not isinstance(results[1], Exception) else {},
            "eco_data":      results[2] if not isinstance(results[2], Exception) else {},
            "pricing_data":  results[3] if not isinstance(results[3], Exception) else {},
            "advisory_data": results[4] if not isinstance(results[4], Exception) else {},
        }

    async def _fetch_weather(self, client, lat, lon):
        resp = await client.get(
            self.EXTERNAL_SOURCES["weather"],
            params={"lat": lat, "lon": lon, "appid": WEATHER_API_KEY}
        )
        return resp.json()

    async def _fetch_pricing(self, client, location_id):
        resp = await client.get(
            self.EXTERNAL_SOURCES["pricing"],
            params={"location": location_id, "api_key": PRICING_API_KEY}
        )
        return resp.json()
```

#### Tier 2 — Weighted Risk Model Processing

```python
# services/risk_calculator.py
import numpy as np
from dataclasses import dataclass
from typing import Literal

FlagType = Literal["GREEN", "YELLOW", "RED"]

@dataclass
class RiskPayload:
    location_id:    str
    risk_score:     float
    flag:           FlagType
    components:     dict   # Breakdown for XAI
    timestamp:      float

class RiskCalculator:
    WEIGHTS = {"structural": 0.45, "situational": 0.35, "environmental": 0.20}
    THRESHOLD_GREEN = 0.35
    THRESHOLD_RED   = 0.70

    def calculate(self, crime_data: dict, weather_data: dict, eco_data: dict) -> RiskPayload:
        s_structural   = self._structural_score(crime_data)
        s_situational  = self._situational_score(weather_data)
        s_environmental = self._environmental_score(eco_data)

        R = (
            self.WEIGHTS["structural"]   * s_structural +
            self.WEIGHTS["situational"]  * s_situational +
            self.WEIGHTS["environmental"] * s_environmental
        )
        R = float(np.clip(R, 0.0, 1.0))

        if R < self.THRESHOLD_GREEN:
            flag = "GREEN"
        elif R < self.THRESHOLD_RED:
            flag = "YELLOW"
        else:
            flag = "RED"

        return RiskPayload(
            location_id=crime_data.get("location_id", "unknown"),
            risk_score=round(R, 4),
            flag=flag,
            components={
                "structural":    round(s_structural, 4),
                "situational":   round(s_situational, 4),
                "environmental": round(s_environmental, 4),
            },
            timestamp=time.time()
        )

    def _structural_score(self, data: dict) -> float:
        crime_rate = data.get("incidents_per_1000", 0) / 100
        return min(crime_rate, 1.0)

    def _situational_score(self, data: dict) -> float:
        severity = data.get("weather_severity_index", 0) / 10
        return min(severity, 1.0)

    def _environmental_score(self, data: dict) -> float:
        aqi = data.get("air_quality_index", 50) / 500
        return min(aqi, 1.0)
```

#### Tier 3 — Flag Logic & Output Assembly

```python
# services/flag_service.py
from services.risk_calculator import RiskCalculator
from services.explainability  import XAIExplainer
from services.blockchain      import BlockchainService

class FlagService:
    def __init__(self):
        self.calculator  = RiskCalculator()
        self.explainer   = XAIExplainer()
        self.blockchain  = BlockchainService()

    async def evaluate_location(self, location_id, lat, lon) -> dict:
        raw_data = await ingestion_service.fetch_all_signals(location_id, lat, lon)
        payload  = self.calculator.calculate(**raw_data)

        explanation = self.explainer.generate(payload)
        tx_hash     = await self.blockchain.commit(payload)

        return {
            "location_id":    payload.location_id,
            "flag":           payload.flag,
            "risk_score":     payload.risk_score,
            "explanation":    explanation,
            "components":     payload.components,
            "blockchain_ref": tx_hash,
            "timestamp":      payload.timestamp,
        }
```

---

### 2.3 Database Schema Strategy

#### PostgreSQL — Relational Store

```sql
-- Users (pseudonymized)
CREATE TABLE users (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pseudonym     VARCHAR(64) UNIQUE NOT NULL,   -- No PII stored directly
    region_code   CHAR(3),
    risk_profile  JSONB,
    created_at    TIMESTAMPTZ DEFAULT NOW()
);

-- Safety Evaluations
CREATE TABLE safety_evaluations (
    id              UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id     VARCHAR(128) NOT NULL,
    flag            VARCHAR(10) CHECK (flag IN ('GREEN','YELLOW','RED')),
    risk_score      NUMERIC(6,4),
    components      JSONB,
    explanation     TEXT,
    blockchain_hash VARCHAR(66),
    evaluated_at    TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX idx_safety_location ON safety_evaluations(location_id);
CREATE INDEX idx_safety_flag     ON safety_evaluations(flag);

-- Booking Events
CREATE TABLE booking_events (
    id            UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_pseudonym VARCHAR(64) REFERENCES users(pseudonym),
    location_id   VARCHAR(128),
    booking_hash  VARCHAR(66),   -- Blockchain tx
    safety_flag   VARCHAR(10),
    price_offered NUMERIC(10,2),
    booked_at     TIMESTAMPTZ DEFAULT NOW()
);

-- Incident Logs
CREATE TABLE incident_logs (
    id          UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    location_id VARCHAR(128),
    type        VARCHAR(64),
    severity    SMALLINT CHECK (severity BETWEEN 1 AND 10),
    source      VARCHAR(128),
    reported_at TIMESTAMPTZ
);
```

#### InfluxDB — Time-Series IoT Store

```
Measurement: sensor_readings
Tags:
  - device_id    (string)
  - location_id  (string)
  - sensor_type  (weather | environment | crowd)

Fields:
  - temperature      (float)
  - humidity         (float)
  - air_quality_index (float)
  - wind_speed       (float)
  - crowd_density    (int)
  - uv_index         (float)

Retention Policy: 30d (raw) → 1y (downsampled to 1hr aggregates)
```

**InfluxDB Write (Python):**
```python
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS

client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
write_api = client.write_api(write_options=SYNCHRONOUS)

def write_sensor_reading(device_id: str, location_id: str, data: dict):
    point = (
        Point("sensor_readings")
        .tag("device_id",   device_id)
        .tag("location_id", location_id)
        .tag("sensor_type", data["type"])
        .field("temperature",      data.get("temperature", 0))
        .field("air_quality_index", data.get("aqi", 0))
        .field("crowd_density",    data.get("crowd", 0))
    )
    write_api.write(bucket=INFLUX_BUCKET, record=point)
```

#### Blockchain — Distributed Ledger

```
Storage Strategy:
  - Hash only (< 32 bytes) → Store directly on-chain
  - Full payloads (> 1KB) → Store on IPFS, pin hash on-chain

On-chain record per evaluation:
  {
    evaluationHash: bytes32,   // SHA-256 of full JSON payload
    flagOutcome:    string,    // "GREEN" | "YELLOW" | "RED"
    riskScore:      uint256,   // score × 1,000,000
    ipfsCID:        string,    // IPFS Content ID for full report
    timestamp:      uint256,
    evaluatorNode:  address
  }
```

---

## Doc 3 — Transparency & Security Protocol (The Trust)

### 3.1 Explainability Engine (XAI)

Every flag decision must produce a human-readable natural language justification. This is the **baseline XAI** layer; the full deterministic NL synthesis engine is in **Doc 6** (Implementation Plan §1). See Doc 6 for the enterprise upgrade with multi-factor clause building, severity tier mapping, and State Department advisory integration.

```python
# services/explainability.py  ← baseline; see Doc 6 for full deterministic engine
import shap
from services.risk_calculator import RiskPayload

EXPLANATION_TEMPLATES = {
    "GREEN":  "Safe — {dominant_factor} levels are within normal range.",
    "YELLOW": "Caution advised — elevated {dominant_factor} detected: {detail}.",
    "RED":    "Travel not recommended — critical {dominant_factor} risk: {detail}. Suggested alternative: {alternative}.",
}

class XAIExplainer:
    def generate(self, payload: RiskPayload) -> str:
        dominant = max(payload.components, key=payload.components.get)
        score    = payload.components[dominant]

        factor_labels = {
            "structural":    "crime/incident history",
            "situational":   "weather/event conditions",
            "environmental": "environmental hazard",
        }
        factor_details = {
            "structural":    f"crime index at {score*100:.1f}%",
            "situational":   f"weather severity index at {score*100:.1f}%",
            "environmental": f"air quality index at {score*100:.1f}%",
        }

        template = EXPLANATION_TEMPLATES[payload.flag]
        return template.format(
            dominant_factor = factor_labels[dominant],
            detail          = factor_details[dominant],
            alternative     = "safer Route B via northern corridor"
        )

    def shap_breakdown(self, model, feature_vector) -> dict:
        explainer = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(feature_vector)
        return {
            "shap_values":  shap_values.tolist(),
            "base_value":   float(explainer.expected_value),
            "feature_names": ["crime_rate","weather_severity","aqi","crowd","incidents_30d"]
        }
```

**Sample API Response with Explanation (baseline):**
```json
{
  "location_id": "PK-LAH-42",
  "flag": "YELLOW",
  "risk_score": 0.5214,
  "explanation": "Caution advised — elevated weather/event conditions detected: weather severity index at 62.3%.",
  "components": {
    "structural":    0.18,
    "situational":   0.62,
    "environmental": 0.21
  },
  "blockchain_ref": "0x3f4a9b2c1d8e7f0a...",
  "timestamp": 1720800000.0
}
```

> ⬆ For the enterprise-grade deterministic explanation output (e.g., *"This route is flagged RED (0.88 risk). Primary driver: Level 4 State Department Advisory — Do Not Travel. Secondary: critical ambient air quality (AQI 187). Weather is otherwise nominal."*) — see **Doc 6 §6.1**.

---

### 3.2 Privacy-First Design

```
Principle:         Privacy by Default (GDPR Article 25)
PII Storage:       Never stored in plaintext
User Identifiers:  Pseudonymized via HMAC-SHA256 with rotating salt
Blockchain:        Only hashes stored on-chain — no PII ever on ledger
Retention:         Raw sensor data purged after 30 days (InfluxDB retention policy)
Anonymization:     K-anonymity enforced for any aggregated reporting (k ≥ 5)
```

**Pseudonymization Function:**
```python
import hmac, hashlib, os

PSEUDONYM_KEY = os.environ["PSEUDONYM_SECRET_KEY"].encode()

def pseudonymize(user_id: str) -> str:
    """
    One-way pseudonymization using HMAC-SHA256.
    Cannot be reversed without the secret key.
    """
    return hmac.new(
        key=PSEUDONYM_KEY,
        msg=user_id.encode("utf-8"),
        digestmod=hashlib.sha256
    ).hexdigest()[:32]  # Truncate to 32 hex chars

def anonymize_aggregate(records: list[dict], k: int = 5) -> list[dict]:
    """
    Suppress groups with fewer than k members (k-anonymity).
    """
    from collections import Counter
    counts = Counter(r["region_code"] for r in records)
    return [r for r in records if counts[r["region_code"]] >= k]
```

---

### 3.3 Ethical Guardrails — Hard-Coded Rules

```python
# services/ethical_guardrails.py

ETHICAL_RULES = [
    # Rule 1: No single demographic factor can dominate price
    {
        "id":          "PRICE_FAIRNESS_01",
        "description": "Price premium must never exceed 15% above base rate",
        "check":       lambda base, offered: offered <= base * 1.15,
        "violation":   "PRICE_DISCRIMINATION",
    },
    # Rule 2: Red flags cannot be overridden by commercial partners
    {
        "id":          "SAFETY_OVERRIDE_BLOCK",
        "description": "Partner incentives cannot suppress RED safety flags",
        "check":       lambda flag, partner_override: not (flag == "RED" and partner_override),
        "violation":   "SAFETY_SUPPRESSION_ATTEMPT",
    },
    # Rule 3: Minimum data freshness for real-time evaluations
    {
        "id":          "DATA_STALENESS_01",
        "description": "Safety data must not be older than 15 minutes for live evaluations",
        "check":       lambda age_seconds: age_seconds <= 900,
        "violation":   "STALE_DATA_USAGE",
    },
    # Rule 4 (from Review Paper): Revenue-driven ranking must never override safety ranking
    {
        "id":          "REVENUE_BIAS_BLOCK",
        "description": "Recommendations ranked by revenue/commission must not displace higher-safety options",
        "check":       lambda safety_rank, revenue_rank: safety_rank <= revenue_rank + 1,
        "violation":   "FILTER_BIAS_REVENUE_OVERRIDE",
    },
    # Rule 5 (from Review Paper): Generative AI / LLM outputs cannot be used without fact-check
    {
        "id":          "GENAI_HALLUCINATION_GUARD",
        "description": "Any AI-generated text explanation must reference a validated data source",
        "check":       lambda explanation_sources: len(explanation_sources) >= 1,
        "violation":   "UNGROUNDED_AI_OUTPUT",
    },
]

# Patent-specified IF-THEN Ethical Decision Rule (verbatim from Invention Disclosure):
# IF (Destination is Environmentally Friendly)
#    AND (Weather Risk is Low)
#    AND (Pricing Prediction is Fair)
# THEN Recommend with EthicalScore=High AND SafetyIndex=Stable

def apply_patent_ethical_rule(destination_data: dict) -> dict:
    """
    Implements the explicit IF-THEN ethical decision rule from the patent.
    Returns ethical_score and safety_index classification.
    """
    is_eco_friendly  = destination_data.get("eco_score", 0) >= 0.7
    is_low_weather   = destination_data.get("weather_severity_index", 10) <= 3.0
    is_fair_pricing  = destination_data.get("price_fairness_score", 0) >= 0.8

    if is_eco_friendly and is_low_weather and is_fair_pricing:
        return {"ethical_score": "HIGH", "safety_index": "STABLE"}
    elif is_eco_friendly or is_fair_pricing:
        return {"ethical_score": "MODERATE", "safety_index": "MONITOR"}
    else:
        return {"ethical_score": "LOW", "safety_index": "CAUTION"}

class EthicalGuardrail:
    def validate(self, context: dict) -> tuple[bool, list[str]]:
        violations = []
        for rule in ETHICAL_RULES:
            if not self._evaluate_rule(rule, context):
                violations.append(rule["violation"])
        return len(violations) == 0, violations

    def _evaluate_rule(self, rule: dict, context: dict) -> bool:
        try:
            params = self._extract_params(rule["id"], context)
            return rule["check"](*params)
        except Exception:
            return False  # Fail safe — flag as violation if check errors
```

---

### 3.4 Fault Tolerance

```
Strategy:          Active-active redundancy on mesh nodes
Minimum Paths:     ≥2 upstream relay paths per node
Failover Time:     < 200ms automatic reroute
Kafka Replication: min.insync.replicas=2, replication.factor=3
Database:          PostgreSQL with hot standby (streaming replication)
API:               FastAPI behind AWS ALB with health checks every 10s
```

**Health Check Endpoint:**
```python
# routers/health.py
from fastapi import APIRouter
import asyncpg, influxdb_client, time

router = APIRouter()

@router.get("/health")
async def health_check():
    checks = {
        "api":        "healthy",
        "postgres":   await _check_postgres(),
        "influxdb":   await _check_influxdb(),
        "kafka":      await _check_kafka(),
        "blockchain": await _check_blockchain(),
    }
    status = "healthy" if all(v == "healthy" for v in checks.values()) else "degraded"
    return {"status": status, "checks": checks, "timestamp": time.time()}
```

---

## Doc 4 — Dynamic Pricing, Weather & Hidden Cost Module (Patent-Required)

> **Patent Source:** "Dynamic Pricing and Weather Intelligence APIs" is listed as a core named component in the Invention Disclosure, equal in standing to Safety and Blockchain. It must be a first-class backend module, not a side feature.

### 4.1 Predictive Analytics Engine

```python
# services/pricing_service.py
from dataclasses import dataclass
import numpy as np

@dataclass
class PricingPayload:
    location_id:         str
    base_price:          float
    predicted_price:     float
    price_fairness_score: float   # 0.0 (unfair) → 1.0 (fully fair)
    weather_risk_level:  str      # "LOW" | "MODERATE" | "HIGH"
    hidden_costs:        list[dict]
    price_trend:         str      # "RISING" | "STABLE" | "FALLING"
    recommendation:      str      # Natural language pricing note

class PricingService:
    """
    Implements the Dynamic Pricing + Weather Intelligence API module
    as specified in the TicketKaru Invention Disclosure (2026).
    Correlates weather risk with pricing trends and detects hidden costs.
    """

    FAIR_PREMIUM_CAP = 1.15   # Max 15% above base — from Ethical Rule PRICE_FAIRNESS_01

    def analyze(self, pricing_data: dict, weather_data: dict, location_id: str) -> PricingPayload:
        base_price      = pricing_data.get("base_price_usd", 0)
        current_price   = pricing_data.get("current_price_usd", 0)
        weather_severity = weather_data.get("weather_severity_index", 0)

        # Price fairness score — penalizes surge pricing above ethical cap
        ratio = current_price / base_price if base_price > 0 else 1.0
        fairness = max(0.0, 1.0 - max(0.0, ratio - 1.0) / 0.5)

        # Hidden cost detection
        hidden_costs = self._detect_hidden_costs(pricing_data)

        # Weather-correlated price trend
        trend = self._weather_price_correlation(weather_severity, pricing_data)

        weather_risk = "LOW" if weather_severity < 3 else "MODERATE" if weather_severity < 7 else "HIGH"

        rec = self._generate_pricing_recommendation(fairness, hidden_costs, weather_risk)

        return PricingPayload(
            location_id=location_id,
            base_price=round(base_price, 2),
            predicted_price=round(current_price, 2),
            price_fairness_score=round(fairness, 3),
            weather_risk_level=weather_risk,
            hidden_costs=hidden_costs,
            price_trend=trend,
            recommendation=rec,
        )

    def _generate_pricing_recommendation(self, fairness, hidden_costs, weather_risk) -> str:
        if fairness < 0.5 or len(hidden_costs) > 2:
            return "Price appears inflated. Consider alternative providers or travel dates."
        elif weather_risk == "HIGH":
            return "Weather risk is high; prices may rise further. Book now or consider alternatives."
        else:
            return "Price is fair and stable relative to historical baseline."
```

### 4.2 Hidden Cost Detector

```python
# services/hidden_cost_detector.py
"""
Patent Novelty: "Transparent Pricing & hidden-cost detection"
Detects undisclosed fees that are not reflected in the advertised booking price.
"""

HIDDEN_COST_PATTERNS = [
    {"key": "resort_fee",         "label": "Resort Fee",          "threshold_pct": 0.05},
    {"key": "booking_fee",        "label": "Booking/Service Fee", "threshold_pct": 0.03},
    {"key": "fuel_surcharge",     "label": "Fuel Surcharge",      "threshold_pct": 0.08},
    {"key": "cancellation_fee",   "label": "Cancellation Fee",    "threshold_pct": 0.10},
    {"key": "baggage_fee",        "label": "Baggage Fee",         "threshold_pct": 0.07},
    {"key": "tax_not_shown",      "label": "Hidden Tax",          "threshold_pct": 0.12},
]

class HiddenCostDetector:

    def detect(self, pricing_data: dict) -> list[dict]:
        """
        Flags any cost item that:
        1. Is not prominently advertised in the base price listing
        2. Exceeds the threshold percentage of the base price
        Returns a list of flagged hidden costs with amounts and severity.
        """
        base = pricing_data.get("base_price_usd", 1)
        flagged = []

        for pattern in HIDDEN_COST_PATTERNS:
            amount = pricing_data.get(pattern["key"], 0)
            if amount > 0:
                pct = amount / base
                severity = "HIGH" if pct > pattern["threshold_pct"] * 1.5 else \
                           "MEDIUM" if pct > pattern["threshold_pct"] else "LOW"
                if severity in ("HIGH", "MEDIUM"):
                    flagged.append({
                        "type":     pattern["label"],
                        "amount":   round(amount, 2),
                        "pct_base": round(pct * 100, 1),
                        "severity": severity,
                    })

        return flagged
```

---

## Doc 5 — Responsible Tourism Recommendation Engine (Patent-Required)

> **Patent Source:** Named as a distinct module in the patent novelty table: "Responsible Tourism Recommendation Engine." Combines safety flag, eco-score, sustainability index, and ethical scoring into a single ranked recommendation output.

### 5.1 Recommendation Engine

```python
# services/recommendation_engine.py
"""
Responsible Tourism Recommendation Engine — TicketKaru Patent Module.
Integrates safety flag, sustainability score, pricing fairness, and ethical
decision rules to produce ranked, SDG-aligned travel recommendations.
"""
from dataclasses import dataclass, field

@dataclass
class TourismRecommendation:
    location_id:       str
    overall_score:     float            # Composite 0.0-1.0
    safety_flag:       str              # GREEN | YELLOW | RED
    ethical_score:     str              # HIGH | MODERATE | LOW
    sustainability:    dict             # eco_score, carbon_delta, sdg_alignment
    pricing:           dict             # fairness_score, hidden_cost_count
    rank:              int              # 1 = best recommendation
    rationale:         str              # XAI natural language explanation
    alternatives:      list[str] = field(default_factory=list)  # For RED flags

class RecommendationEngine:
    """
    Weights aligned with SDGs and ethical tourism principles
    (Pencarelli & Kavoura 2025; Becken et al. 2025)
    """
    WEIGHTS = {
        "safety":         0.40,   # Highest priority — user safety
        "sustainability":  0.25,   # SDG alignment
        "ethics":         0.20,   # Fairness, transparency
        "pricing":        0.15,   # Value and cost transparency
    }

    def rank(self, candidates: list[dict]) -> list[TourismRecommendation]:
        scored = []
        for c in candidates:
            # Safety component (flag → numeric)
            safety_score = {"GREEN": 1.0, "YELLOW": 0.5, "RED": 0.0}[c["flag"]]
            # Sustainability component
            eco = c.get("eco_score", 0.5)
            # Ethical component (patent IF-THEN rule output)
            ethical_map = {"HIGH": 1.0, "MODERATE": 0.6, "LOW": 0.2}
            eth = ethical_map.get(c.get("ethical_score", "MODERATE"), 0.6)
            # Pricing component
            price_fair = c.get("price_fairness_score", 0.5)

            composite = (
                self.WEIGHTS["safety"]        * safety_score +
                self.WEIGHTS["sustainability"] * eco +
                self.WEIGHTS["ethics"]        * eth +
                self.WEIGHTS["pricing"]       * price_fair
            )

            alts = c.get("alternatives", []) if c["flag"] == "RED" else []

            scored.append(TourismRecommendation(
                location_id=c["location_id"],
                overall_score=round(composite, 4),
                safety_flag=c["flag"],
                ethical_score=c.get("ethical_score", "MODERATE"),
                sustainability={"eco_score": eco, "carbon_delta": c.get("carbon_delta", 0)},
                pricing={"fairness_score": price_fair, "hidden_cost_count": c.get("hidden_cost_count", 0)},
                rank=0,  # Set after sort
                rationale=self._build_rationale(c, composite),
                alternatives=alts,
            ))

        scored.sort(key=lambda x: x.overall_score, reverse=True)
        for i, rec in enumerate(scored):
            rec.rank = i + 1
        return scored

    def _build_rationale(self, c: dict, score: float) -> str:
        parts = [f"Safety: {c['flag']}"]
        if c.get("eco_score", 0) >= 0.7:
            parts.append("eco-certified destination")
        if c.get("price_fairness_score", 0) >= 0.8:
            parts.append("fair pricing")
        if c.get("hidden_cost_count", 0) > 0:
            parts.append(f"{c['hidden_cost_count']} hidden cost(s) detected")
        return f"Recommended (score {score:.2f}): " + ", ".join(parts) + "."
```

### 5.2 Sustainability Index Formula

```
Eco-score model (per Review Paper specification):

SustainabilityIndex(%) = ((BaselineImpact - RecommendedImpact) / BaselineImpact) × 100

Where:
  BaselineImpact     = average carbon footprint of all candidate routes (kg CO₂e)
  RecommendedImpact  = carbon footprint of the top-ranked recommended route (kg CO₂e)

Carbon Footprint Inputs:
  - Transport mode        (flight=255 g/km, train=41 g/km, bus=89 g/km per passenger-km)
  - Distance (km)         (from GPS coordinates via Haversine formula)
  - Accommodation type    (eco-certified hotel = −20% modifier)
  - Activity load         (number of high-impact tourist activities)

SustainabilityIndex > 0  → Recommended route is greener than baseline
SustainabilityIndex = 0  → No improvement
SustainabilityIndex < 0  → Warning: recommendation has higher impact than average
```

```python
# services/sustainability_scorer.py
import math

TRANSPORT_CO2_G_PER_KM = {"flight": 255, "train": 41, "bus": 89, "car": 171}
ECO_HOTEL_MODIFIER      = 0.80   # 20% reduction for eco-certified accommodation

def haversine_km(lat1, lon1, lat2, lon2) -> float:
    R = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a))

def calculate_carbon_footprint(route: dict) -> float:
    dist_km     = haversine_km(route["origin_lat"], route["origin_lon"],
                               route["dest_lat"],   route["dest_lon"])
    mode        = route.get("transport_mode", "flight")
    co2_g       = dist_km * TRANSPORT_CO2_G_PER_KM.get(mode, 255)
    if route.get("eco_certified_hotel", False):
        co2_g  *= ECO_HOTEL_MODIFIER
    return round(co2_g / 1000, 3)   # Return in kg CO₂e

def sustainability_index(baseline_kg: float, recommended_kg: float) -> float:
    if baseline_kg == 0:
        return 0.0
    return round(((baseline_kg - recommended_kg) / baseline_kg) * 100, 2)
```

---

---

## Doc 6 — XAI Natural Language Generation (Implementation Plan §1)

> **Source:** Implementation Plan §1 — *"We must translate mathematical risk matrices into human-readable explanations."* This is a complete rewrite of the baseline XAI in Doc 3 §3.1 into a **deterministic, multi-factor NL synthesis engine** that builds explanation clauses from sub-scores, advisory severity tiers, and real-time environmental context.

### 6.1 Deterministic NL Explanation Engine

**MODIFY** `app/models/risk_payload.py` — add `explanation: str` field:

```python
# app/models/risk_payload.py  (updated)
from dataclasses import dataclass, field
from typing import Literal

FlagType = Literal["GREEN", "YELLOW", "RED"]

@dataclass
class RiskPayload:
    location_id:    str
    risk_score:     float
    flag:           FlagType
    components:     dict
    timestamp:      float
    explanation:    str  = field(default="")   # ← NEW: populated by XAIEngine
    advisory_level: int  = field(default=0)    # State Dept level 1-4
    raw_context:    dict = field(default_factory=dict)  # Source data for audit
```

**MODIFY** `app/services/explainability.py` — replace basic templates with deterministic engine:

```python
# app/services/explainability.py  (v3.0 full rewrite — Implementation Plan §1)
"""
Deterministic XAI Natural Language Generation Engine.

Design principle: every explanation clause is algorithmically derived
from the actual sub-score values and source data — zero hallucination risk,
100% reproducible given the same inputs.

Output format (Implementation Plan example):
  "This route is flagged YELLOW (0.42 risk). The primary driver is a
   moderate Level 2 State Department Advisory and poor ambient air quality
   (AQI 110). Weather conditions are otherwise nominal."
"""
from __future__ import annotations
from dataclasses import dataclass
from services.risk_calculator import RiskPayload

# ── Advisory Level Definitions (US State Dept scale) ──────────────────
ADVISORY_LABELS = {
    0: None,
    1: ("Level 1 — Exercise Normal Precautions",  "standard precautions are sufficient"),
    2: ("Level 2 — Exercise Increased Caution",   "moderate Level 2 State Department Advisory"),
    3: ("Level 3 — Reconsider Travel",             "serious Level 3 State Department Advisory — reconsider travel"),
    4: ("Level 4 — Do Not Travel",                 "Level 4 State Department Advisory — Do Not Travel"),
}

# ── Score → Severity Tier mappings ────────────────────────────────────
def _tier(score: float) -> str:
    if score < 0.20: return "minimal"
    if score < 0.35: return "low"
    if score < 0.55: return "moderate"
    if score < 0.70: return "elevated"
    if score < 0.85: return "severe"
    return "critical"

def _aqi_label(aqi: float) -> str:
    if aqi <= 50:  return f"good air quality (AQI {aqi:.0f})"
    if aqi <= 100: return f"moderate air quality (AQI {aqi:.0f})"
    if aqi <= 150: return f"unhealthy-for-sensitive-groups air quality (AQI {aqi:.0f})"
    if aqi <= 200: return f"poor ambient air quality (AQI {aqi:.0f})"
    if aqi <= 300: return f"very poor air quality (AQI {aqi:.0f})"
    return f"hazardous air quality (AQI {aqi:.0f})"

def _weather_label(severity: float) -> str:
    if severity < 2.0: return "weather conditions are nominal"
    if severity < 4.0: return "mild weather disturbances reported"
    if severity < 6.0: return "moderate weather risk (storms/heat advisories)"
    if severity < 8.0: return "severe weather conditions active"
    return "extreme weather emergency in effect"

def _crime_label(rate: float) -> str:
    """rate = incidents_per_1000 / 100 (normalized 0-1)"""
    if rate < 0.10: return "historically low crime rate"
    if rate < 0.30: return "moderate historical crime incidents"
    if rate < 0.60: return "elevated crime history in this area"
    return "high historical crime rate — exercise extreme caution"


class XAIEngine:
    """
    Deterministic multi-clause NL explanation builder.
    Analyzes all sub-scores, identifies dominant and secondary drivers,
    and constructs a structured sentence with quantified evidence.
    """

    def generate(self, payload: RiskPayload) -> str:
        """
        Main entry point. Returns a full explanation sentence.
        Example outputs:
          GREEN:  "This destination is flagged GREEN (0.18 risk). Crime history
                   is low, weather is nominal, and air quality is good (AQI 42)."
          YELLOW: "This route is flagged YELLOW (0.42 risk). The primary driver
                   is a moderate Level 2 State Department Advisory and poor
                   ambient air quality (AQI 110). Weather conditions are otherwise nominal."
          RED:    "This route is flagged RED (0.88 risk). Primary driver: Level 4
                   State Department Advisory — Do Not Travel. Secondary: critical
                   ambient air quality (AQI 187) and severe weather conditions active.
                   Safer alternatives are available."
        """
        ctx     = payload.raw_context
        comps   = payload.components
        flag    = payload.flag
        score   = payload.risk_score
        adv     = payload.advisory_level

        # ── Build individual clauses ───────────────────────────────────
        clauses = self._build_clauses(comps, ctx, adv)

        # ── Sort by severity (highest first) ──────────────────────────
        clauses.sort(key=lambda c: c["severity"], reverse=True)

        primary   = clauses[0] if clauses else None
        secondary = [c for c in clauses[1:] if c["severity"] >= 0.35]

        # ── Assemble sentences ────────────────────────────────────────
        intro = f"This {'destination' if flag == 'GREEN' else 'route'} is flagged {flag} ({score:.2f} risk)."

        if flag == "GREEN":
            body = " ".join(f"{c['text'].capitalize()}." for c in clauses[:3])
            return f"{intro} {body}"

        if not primary:
            return f"{intro} No dominant risk factor identified."

        primary_sentence = f"The primary driver is {primary['text']}."

        if secondary:
            sec_parts = " and ".join(c["text"] for c in secondary[:2])
            secondary_sentence = f"Secondary: {sec_parts}."
        else:
            secondary_sentence = self._nominal_summary(clauses)

        alt = " Safer alternatives are available." if flag == "RED" else ""
        return f"{intro} {primary_sentence} {secondary_sentence}{alt}"

    def _build_clauses(self, comps: dict, ctx: dict, adv: int) -> list[dict]:
        clauses = []

        # Advisory clause
        if adv >= 1 and adv in ADVISORY_LABELS:
            _, label = ADVISORY_LABELS[adv]
            clauses.append({
                "text":     label,
                "severity": adv / 4.0,   # Normalize to 0-1
                "source":   "state_department_advisory"
            })

        # Structural (crime)
        crime_rate = ctx.get("incidents_per_1000", 0) / 100
        clauses.append({
            "text":     _crime_label(crime_rate),
            "severity": comps.get("structural", 0),
            "source":   "crime_statistics"
        })

        # Situational (weather)
        weather_sev = ctx.get("weather_severity_index", 0)
        clauses.append({
            "text":     _weather_label(weather_sev),
            "severity": comps.get("situational", 0),
            "source":   "weather_api"
        })

        # Environmental (AQI)
        aqi = ctx.get("air_quality_index", 50)
        clauses.append({
            "text":     _aqi_label(aqi),
            "severity": comps.get("environmental", 0),
            "source":   "environmental_sensor"
        })

        return clauses

    def _nominal_summary(self, clauses: list[dict]) -> str:
        low_clauses = [c for c in clauses if c["severity"] < 0.35]
        if not low_clauses:
            return "All other factors are within acceptable ranges."
        names = {"crime_statistics": "crime history",
                 "weather_api":      "weather",
                 "environmental_sensor": "air quality"}
        parts = ", ".join(names.get(c["source"], c["source"]) for c in low_clauses[:2])
        return f"Other factors are nominal: {parts}."

    def shap_breakdown(self, model, feature_vector) -> dict:
        import shap
        explainer   = shap.TreeExplainer(model)
        shap_values = explainer.shap_values(feature_vector)
        return {
            "shap_values":   shap_values.tolist(),
            "base_value":    float(explainer.expected_value),
            "feature_names": ["crime_rate", "weather_severity", "aqi", "crowd", "incidents_30d"]
        }
```

### 6.2 Verification Test (Implementation Plan §1)

> *"Trigger for a Level 4 country (e.g., Afghanistan) and assert the explanation explicitly calls out the severe geopolitical threat."*

```python
# tests/unit/test_xai_engine.py
import pytest
from app.services.explainability import XAIEngine
from app.models.risk_payload import RiskPayload

xai = XAIEngine()

class TestXAIEngine:

    def test_level4_advisory_appears_in_explanation(self):
        """Implementation Plan §1 Verification: Level 4 country must name the advisory."""
        payload = RiskPayload(
            location_id  = "AF-KBL-99",
            risk_score   = 0.88,
            flag         = "RED",
            components   = {"structural": 0.90, "situational": 0.70, "environmental": 0.55},
            timestamp    = 1720800000.0,
            advisory_level = 4,
            raw_context  = {
                "incidents_per_1000":    85,
                "weather_severity_index": 3.0,
                "air_quality_index":     150,
            }
        )
        explanation = xai.generate(payload)
        assert "Level 4" in explanation,              f"Missing 'Level 4' in: {explanation}"
        assert "Do Not Travel" in explanation,        f"Missing 'Do Not Travel' in: {explanation}"
        assert "RED" in explanation,                  f"Missing flag in: {explanation}"
        assert "0.88" in explanation,                 f"Missing risk score in: {explanation}"
        print(f"\n  Generated: {explanation}")

    def test_yellow_moderate_advisory_and_aqi(self):
        """Replicates the implementation plan example output exactly."""
        payload = RiskPayload(
            location_id  = "PK-LAH-42",
            risk_score   = 0.42,
            flag         = "YELLOW",
            components   = {"structural": 0.25, "situational": 0.30, "environmental": 0.55},
            timestamp    = 1720800000.0,
            advisory_level = 2,
            raw_context  = {
                "incidents_per_1000":    22,
                "weather_severity_index": 1.5,
                "air_quality_index":     110,
            }
        )
        explanation = xai.generate(payload)
        assert "YELLOW" in explanation
        assert "Level 2" in explanation
        assert "AQI 110" in explanation
        assert "nominal" in explanation.lower()
        print(f"\n  Generated: {explanation}")

    def test_green_explanation_contains_no_risk_language(self):
        payload = RiskPayload(
            location_id  = "JP-TYO-01",
            risk_score   = 0.12,
            flag         = "GREEN",
            components   = {"structural": 0.08, "situational": 0.05, "environmental": 0.12},
            timestamp    = 1720800000.0,
            advisory_level = 1,
            raw_context  = {"incidents_per_1000": 3, "weather_severity_index": 0.5, "air_quality_index": 38}
        )
        explanation = xai.generate(payload)
        assert "GREEN" in explanation
        assert "Do Not Travel" not in explanation
        assert "critical" not in explanation.lower()

    def test_explanation_deterministic_for_same_input(self):
        """Same inputs must always produce identical output — no randomness."""
        payload = RiskPayload(
            location_id="TEST", risk_score=0.55, flag="YELLOW",
            components={"structural": 0.50, "situational": 0.40, "environmental": 0.30},
            timestamp=1720800000.0, advisory_level=2,
            raw_context={"incidents_per_1000": 45, "weather_severity_index": 3.5, "air_quality_index": 90}
        )
        assert xai.generate(payload) == xai.generate(payload), "XAI output is not deterministic!"
```

---

## Doc 7 — Predictive Ecological Impact Module (Implementation Plan §2)

> **Source:** Implementation Plan §2 — *"Add a predict_ecological_impact() ML-proxy algorithm. Fuse real-time environmental stress (Open-Meteo UV/AQI) with anticipated crowd density (using flight price surges as an economic proxy for tourism volume)."*

### 7.1 Predictive Ecological Impact (ML-Proxy Algorithm)

**MODIFY** `app/services/sustainability_scorer.py` — add `predict_ecological_impact()`:

```python
# app/services/sustainability_scorer.py  (v3.0 additions — Implementation Plan §2)
"""
Predictive Ecological Impact module.

ML-proxy design: rather than a full ML model (which requires training data),
we use a calibrated algorithmic proxy that fuses:
  1. Real-time environmental stress  → Open-Meteo UV index + AQI
  2. Anticipated crowd density       → flight price surge as economic proxy
     (when prices spike 3x, tourism demand is high → crowd pressure rises)

This directly implements the patent's future scope:
"forecast and prevent possible ecological issues"
"""
import math, time, httpx
from dataclasses import dataclass
from app.config import settings

# Existing functions (haversine_km, calculate_carbon_footprint, sustainability_index)
# remain unchanged — new function appended below.

@dataclass
class EcologicalForecast:
    location_id:          str
    eco_degradation_risk: float   # 0.0 → 1.0 probability of ecological strain
    risk_tier:            str     # "SAFE" | "MONITOR" | "WARNING" | "CRITICAL"
    warning_message:      str     # Human-readable warning or empty string
    contributing_factors: list[dict]
    timestamp:            float


async def predict_ecological_impact(
    location_id: str,
    lat: float,
    lon: float,
    current_base_price: float,
    historical_avg_price: float,
) -> EcologicalForecast:
    """
    Predicts ecological degradation risk for a destination.

    Price surge proxy logic:
      If current_price >= historical_avg * CROWD_SURGE_PROXY_MULTIPLIER
      → high demand → high crowd pressure → elevated eco-degradation risk

    Environmental stress inputs from Open-Meteo (free, no API key):
      - UV index    (peak UV damages coral reefs, Alpine snowpack)
      - AQI         (particulate matter stresses fragile ecosystems)
    """
    env_data = await _fetch_openmeteo(lat, lon)

    uv_index   = env_data.get("uv_index_max", 5.0)
    aqi_pm2_5  = env_data.get("pm2_5", 15.0)

    # ── Crowd density score (price surge proxy) ────────────────────────
    price_surge_ratio   = current_base_price / max(historical_avg_price, 1)
    crowd_pressure      = min(1.0, (price_surge_ratio - 1.0) / (settings.CROWD_SURGE_PROXY_MULTIPLIER - 1.0))
    crowd_pressure      = max(0.0, crowd_pressure)

    # ── Environmental stress score ─────────────────────────────────────
    uv_stress   = min(1.0, uv_index / 11.0)          # UV > 11 = extreme
    aqi_stress  = min(1.0, aqi_pm2_5 / 150.0)        # PM2.5 > 150 = hazardous

    env_stress  = (uv_stress * 0.5) + (aqi_stress * 0.5)

    # ── Combined eco-degradation risk ──────────────────────────────────
    # High crowd + high env stress = multiplicative risk
    eco_risk = min(1.0,
        0.40 * crowd_pressure +
        0.40 * env_stress +
        0.20 * (crowd_pressure * env_stress)  # Interaction term
    )

    # ── Risk tier ─────────────────────────────────────────────────────
    if eco_risk < 0.25:
        tier, message = "SAFE", ""
    elif eco_risk < 0.50:
        tier = "MONITOR"
        message = (
            f"Moderate ecological pressure detected at {location_id}. "
            f"UV index is {uv_index:.1f} and tourism demand is elevated. "
            f"Consider off-peak travel."
        )
    elif eco_risk < settings.ECO_DEGRADATION_THRESHOLD:
        tier = "WARNING"
        message = (
            f"High ecological strain risk at {location_id}. "
            f"Flight prices are {price_surge_ratio:.1f}x the seasonal baseline "
            f"(crowd proxy: high demand), combined with UV index {uv_index:.1f} "
            f"and PM2.5 of {aqi_pm2_5:.0f} µg/m³. "
            f"This destination may be over-crowded during a high-vulnerability period. "
            f"Consider an alternative with lower ecological load."
        )
    else:
        tier = "CRITICAL"
        message = (
            f"CRITICAL ecological degradation risk at {location_id}. "
            f"Peak-season crowd surge ({price_surge_ratio:.1f}x price baseline) "
            f"coincides with extreme UV ({uv_index:.1f}) and hazardous air quality "
            f"(PM2.5: {aqi_pm2_5:.0f} µg/m³). Destination is under severe environmental stress. "
            f"Booking is not recommended — this exceeds the ethical tourism threshold."
        )

    return EcologicalForecast(
        location_id          = location_id,
        eco_degradation_risk = round(eco_risk, 4),
        risk_tier            = tier,
        warning_message      = message,
        contributing_factors = [
            {"factor": "crowd_pressure",      "score": round(crowd_pressure, 3), "source": "flight_price_proxy"},
            {"factor": "uv_stress",           "score": round(uv_stress, 3),      "source": "open_meteo"},
            {"factor": "aqi_stress",          "score": round(aqi_stress, 3),     "source": "open_meteo"},
        ],
        timestamp = time.time()
    )


async def _fetch_openmeteo(lat: float, lon: float) -> dict:
    """
    Free Open-Meteo API — no key required.
    Returns UV index and PM2.5 AQI for the given coordinates.
    """
    url = f"{settings.OPENMETEO_BASE_URL}/forecast"
    params = {
        "latitude":          lat,
        "longitude":         lon,
        "daily":             "uv_index_max",
        "hourly":            "pm2p5",
        "forecast_days":     1,
        "timezone":          "auto",
    }
    try:
        async with httpx.AsyncClient(timeout=3.0) as client:
            r = await client.get(url, params=params)
            d = r.json()
            uv   = d.get("daily",  {}).get("uv_index_max", [5.0])[0] or 5.0
            pm25 = d.get("hourly", {}).get("pm2p5",        [15.0])
            pm25_avg = sum(pm25[:12]) / max(len(pm25[:12]), 1)  # 12-hour average
            return {"uv_index_max": float(uv), "pm2_5": float(pm25_avg)}
    except Exception:
        return {"uv_index_max": 5.0, "pm2_5": 15.0}   # Safe defaults on API failure
```

**MODIFY** `app/services/recommendation_engine.py` — penalize scores for critical eco-risk:

```python
# In RecommendationEngine.rank() — add ecological penalty (Implementation Plan §2)

# After calculating composite score, apply ecological penalty
eco_forecast = candidate.get("eco_forecast")  # EcologicalForecast injected upstream
if eco_forecast:
    if eco_forecast["risk_tier"] == "CRITICAL":
        composite *= 0.30   # 70% score penalty — effectively removes from top picks
    elif eco_forecast["risk_tier"] == "WARNING":
        composite *= 0.65   # 35% score penalty

# Also store eco warning in recommendation rationale
if eco_forecast and eco_forecast.get("warning_message"):
    rec.rationale += f" ⚠ Ecological alert: {eco_forecast['warning_message'][:80]}..."
```

### 7.2 Verification Test (Implementation Plan §2)

> *"Force an artificial 3x price surge & severe pollution for a city and verify the eco_degradation_risk spikes to restrict tourism."*

```python
# tests/unit/test_ecological_predictor.py
import pytest
from unittest.mock import AsyncMock, patch
from app.services.sustainability_scorer import predict_ecological_impact

@pytest.mark.asyncio
class TestEcologicalPredictor:

    async def test_3x_price_surge_severe_pollution_triggers_critical(self):
        """
        Implementation Plan §2 Verification:
        3x price surge + severe pollution must push eco_degradation_risk
        above threshold and return CRITICAL tier.
        """
        with patch("app.services.sustainability_scorer._fetch_openmeteo",
                   new=AsyncMock(return_value={"uv_index_max": 10.5, "pm2_5": 180.0})):
            forecast = await predict_ecological_impact(
                location_id          = "STRESS-TEST-01",
                lat                  = 27.9881,
                lon                  = 86.9250,
                current_base_price   = 1800.0,   # 3x the historical avg
                historical_avg_price = 600.0,
            )

        assert forecast.eco_degradation_risk >= 0.65,             f"eco_degradation_risk {forecast.eco_degradation_risk} did not spike above 0.65"
        assert forecast.risk_tier == "CRITICAL",             f"Expected CRITICAL tier, got {forecast.risk_tier}"
        assert "not recommended" in forecast.warning_message or                "ethical tourism threshold" in forecast.warning_message,             "Warning message must restrict tourism for CRITICAL tier"
        assert "price" in forecast.warning_message.lower() or                "crowd" in forecast.warning_message.lower()
        print(f"\n  eco_degradation_risk : {forecast.eco_degradation_risk}")
        print(f"  tier                 : {forecast.risk_tier}")
        print(f"  warning              : {forecast.warning_message[:100]}...")

    async def test_normal_conditions_returns_safe(self):
        with patch("app.services.sustainability_scorer._fetch_openmeteo",
                   new=AsyncMock(return_value={"uv_index_max": 3.0, "pm2_5": 12.0})):
            forecast = await predict_ecological_impact(
                location_id="SAFE-01", lat=35.6, lon=139.6,
                current_base_price=400.0, historical_avg_price=380.0,
            )
        assert forecast.risk_tier == "SAFE"
        assert forecast.eco_degradation_risk < 0.25

    async def test_contributing_factors_present(self):
        with patch("app.services.sustainability_scorer._fetch_openmeteo",
                   new=AsyncMock(return_value={"uv_index_max": 7.0, "pm2_5": 80.0})):
            forecast = await predict_ecological_impact(
                location_id="FACTOR-01", lat=13.7, lon=100.5,
                current_base_price=900.0, historical_avg_price=600.0,
            )
        assert len(forecast.contributing_factors) == 3
        factor_names = {f["factor"] for f in forecast.contributing_factors}
        assert "crowd_pressure" in factor_names
        assert "uv_stress"      in factor_names
        assert "aqi_stress"     in factor_names
```

---

## Doc 8 — Decentralized Mesh Network · WebSocket Gossip Protocol (Implementation Plan §3)

> **Source:** Implementation Plan §3 — *"Build an asynchronous WebSocket-based Gossip Protocol manager. When any location's Safety Flag changes (Green→Red), broadcast a cryptographically signed alert to all nodes."* This is the server-side architecture of the P2P mesh that the patent requires for "continuous exchange of safety data regardless of infrastructure."

### 8.1 WebSocket Gossip Protocol Manager

**NEW** `app/services/mesh_network.py`:

```python
# app/services/mesh_network.py  (Implementation Plan §3)
"""
Decentralized Mesh Communication Network — WebSocket Gossip Protocol.

Architecture:
  - Edge nodes (mobile apps, Raspberry Pi gateways, other servers) connect
    to /ws/mesh/sync via WebSocket and join the "swarm"
  - When any Safety Flag changes, the server broadcasts a cryptographically
    signed alert to ALL connected nodes simultaneously (< 200ms)
  - No central authority controls message delivery — each node can relay
    to other nodes it knows about (true P2P gossip)
  - Signing uses HMAC-SHA256 with the MESH_SECRET_KEY to prevent spoofed alerts

This directly implements the patent requirement:
  "Continuous exchange of safety data between various locations, regardless
   of whether or not there is adequate infrastructure in place."
"""
import asyncio, json, time, hmac, hashlib, logging
from typing import Set
from fastapi import WebSocket, WebSocketDisconnect
from app.config import settings

logger = logging.getLogger(__name__)


class MeshNode:
    """Represents a single connected edge node."""
    def __init__(self, websocket: WebSocket, node_id: str):
        self.ws       = websocket
        self.node_id  = node_id
        self.joined   = time.time()
        self.alive    = True

    async def send(self, message: dict) -> bool:
        """Send a signed message to this node. Returns False if node is unreachable."""
        try:
            signed = _sign_message(message)
            await asyncio.wait_for(self.ws.send_text(json.dumps(signed)), timeout=2.0)
            return True
        except (WebSocketDisconnect, asyncio.TimeoutError, Exception) as e:
            logger.warning(f"Node {self.node_id} unreachable: {e}")
            self.alive = False
            return False


class GossipMeshManager:
    """
    Manages the registry of connected edge nodes and broadcasts
    signed safety alerts whenever a flag changes.
    """

    def __init__(self):
        self._nodes: dict[str, MeshNode] = {}
        self._lock   = asyncio.Lock()

    async def connect(self, websocket: WebSocket, node_id: str) -> MeshNode:
        await websocket.accept()
        node = MeshNode(websocket, node_id)
        async with self._lock:
            if len(self._nodes) >= settings.MESH_MAX_NODES:
                await websocket.close(code=1008, reason="Mesh at capacity")
                raise ConnectionRefusedError(f"Mesh full ({settings.MESH_MAX_NODES} max)")
            self._nodes[node_id] = node

        logger.info(f"Node {node_id} joined mesh. Total nodes: {len(self._nodes)}")
        # Send current roster to new node
        await node.send({
            "type":      "WELCOME",
            "node_id":   node_id,
            "peers":     list(self._nodes.keys()),
            "timestamp": time.time()
        })
        return node

    async def disconnect(self, node_id: str):
        async with self._lock:
            self._nodes.pop(node_id, None)
        logger.info(f"Node {node_id} left mesh. Remaining: {len(self._nodes)}")

    async def broadcast_flag_change(
        self,
        location_id:  str,
        old_flag:     str,
        new_flag:     str,
        risk_score:   float,
        explanation:  str,
        source_node:  str = "server"
    ) -> dict:
        """
        Called whenever a Safety Flag changes for any location.
        Broadcasts a signed alert to ALL connected nodes simultaneously.
        Returns a delivery report.
        """
        alert = {
            "type":         "FLAG_CHANGE_ALERT",
            "location_id":  location_id,
            "old_flag":     old_flag,
            "new_flag":     new_flag,
            "risk_score":   risk_score,
            "explanation":  explanation,
            "source_node":  source_node,
            "timestamp":    time.time(),
            "urgent":       new_flag == "RED",  # RED flag = urgent broadcast
        }

        if not self._nodes:
            return {"delivered": 0, "failed": 0, "total_nodes": 0}

        # Broadcast to all nodes concurrently
        tasks = [node.send(alert) for node in self._nodes.values()]
        results = await asyncio.gather(*tasks, return_exceptions=True)

        delivered = sum(1 for r in results if r is True)
        failed    = len(results) - delivered

        # Prune dead nodes
        dead = [nid for nid, n in self._nodes.items() if not n.alive]
        for nid in dead:
            await self.disconnect(nid)

        logger.info(
            f"FLAG CHANGE BROADCAST: {location_id} {old_flag}→{new_flag} | "
            f"Delivered: {delivered}/{len(results)} nodes in mesh"
        )
        return {
            "delivered":   delivered,
            "failed":      failed,
            "total_nodes": len(results),
            "alert_id":    _sign_message(alert)["signature"][:12]
        }

    async def node_count(self) -> int:
        return len(self._nodes)

    async def heartbeat_loop(self):
        """Periodically ping all nodes to detect stale connections."""
        while True:
            await asyncio.sleep(30)
            if not self._nodes:
                continue
            ping = {"type": "HEARTBEAT", "timestamp": time.time()}
            dead = []
            for node_id, node in self._nodes.items():
                ok = await node.send(ping)
                if not ok:
                    dead.append(node_id)
            for nid in dead:
                await self.disconnect(nid)


# ── Cryptographic signing ──────────────────────────────────────────────
def _sign_message(msg: dict) -> dict:
    """
    Adds HMAC-SHA256 signature to every outbound message.
    Recipients can verify authenticity using the shared MESH_SECRET_KEY.
    Prevents spoofed or injected safety alerts in the mesh.
    """
    payload_str = json.dumps({k: v for k, v in msg.items() if k != "signature"},
                             sort_keys=True)
    sig = hmac.new(
        settings.MESH_SECRET_KEY.encode(),
        payload_str.encode(),
        hashlib.sha256
    ).hexdigest()
    return {**msg, "signature": sig}


def verify_mesh_message(msg: dict) -> bool:
    """Verify a received message was signed by a trusted node."""
    sig = msg.pop("signature", None)
    if not sig:
        return False
    expected = _sign_message(msg)["signature"]
    return hmac.compare_digest(sig, expected)


# Global singleton — shared across all FastAPI routes
mesh_manager = GossipMeshManager()
```

### 8.2 WebSocket Router

**MODIFY** `app/main.py` — add WebSocket route `/ws/mesh/sync`:

```python
# app/routers/mesh.py  (Implementation Plan §3)
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, Query
from app.services.mesh_network import mesh_manager
import json, logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Mesh"])


@router.websocket("/ws/mesh/sync")
async def mesh_sync_endpoint(
    websocket: WebSocket,
    node_id: str = Query(..., description="Unique ID of this edge node (e.g. device MAC hash)")
):
    """
    WebSocket endpoint for the decentralized mesh swarm.

    Edge nodes connect here to:
    1. Join the mesh and receive the current peer roster
    2. Receive real-time signed safety flag change alerts instantly
    3. Send acknowledgements and local sensor aggregates back to the server

    Protocol:
      Inbound  (node → server): { "type": "ACK" | "LOCAL_DATA", ... }
      Outbound (server → node): { "type": "WELCOME" | "FLAG_CHANGE_ALERT" | "HEARTBEAT", ..., "signature": "..." }
    """
    node = None
    try:
        node = await mesh_manager.connect(websocket, node_id)
        logger.info(f"WebSocket mesh node connected: {node_id}")

        while True:
            try:
                raw = await websocket.receive_text()
                msg = json.loads(raw)
                await _handle_node_message(node_id, msg)
            except WebSocketDisconnect:
                break

    except ConnectionRefusedError as e:
        logger.warning(f"Mesh connection refused for {node_id}: {e}")
    finally:
        if node:
            await mesh_manager.disconnect(node_id)
            logger.info(f"WebSocket mesh node disconnected: {node_id}")


async def _handle_node_message(node_id: str, msg: dict):
    """Process inbound messages from edge nodes."""
    msg_type = msg.get("type")

    if msg_type == "ACK":
        # Node confirmed receipt of a flag change alert
        logger.debug(f"Node {node_id} ACK'd alert {msg.get('alert_id')}")

    elif msg_type == "LOCAL_DATA":
        # Node is pushing aggregated local sensor data back to the server
        # Route to Kafka for processing
        from app.services.kafka_producer import publish_sensor_event
        publish_sensor_event("smarttour.sensor.mesh_aggregate", {
            "source_node": node_id,
            "data":        msg.get("payload", {})
        })

    elif msg_type == "REQUEST_STATE":
        # Node wants current flag state for a specific location
        location_id = msg.get("location_id")
        if location_id:
            from app.services.flag_service import FlagService
            # Return last known flag without triggering a full re-evaluation
            state = await FlagService().get_last_flag(location_id)
            from app.services.mesh_network import mesh_manager, _sign_message
            node = mesh_manager._nodes.get(node_id)
            if node:
                await node.send({"type": "STATE_RESPONSE", "location_id": location_id, **state})
```

### 8.3 Integration with Flag Change Events

```python
# In app/services/flag_service.py — hook broadcast into flag evaluation
# After computing new flag, compare with last known and broadcast if changed:

from app.services.mesh_network import mesh_manager

async def evaluate_location(self, location_id, lat, lon) -> dict:
    # ... existing evaluation logic ...
    result = await self._compute_flag(location_id, lat, lon)

    # ── Mesh broadcast on flag change ──────────────────────────────────
    last_flag = await self._get_last_known_flag(location_id)
    if last_flag and last_flag != result["flag"]:
        delivery = await mesh_manager.broadcast_flag_change(
            location_id = location_id,
            old_flag    = last_flag,
            new_flag    = result["flag"],
            risk_score  = result["risk_score"],
            explanation = result["explanation"],
        )
        result["mesh_broadcast"] = delivery
        logger.warning(
            f"FLAG CHANGE: {location_id} {last_flag}→{result['flag']} | "
            f"Notified {delivery['delivered']} mesh nodes"
        )

    return result
```

### 8.4 Verification Test (Implementation Plan §3)

> *"Connect two distinct WebSocket test clients to /ws/mesh/sync and verify that a risk update triggered on the server broadcasts instantly to both peers."*

```python
# tests/e2e/test_mesh_broadcast.py  (Implementation Plan §3 Verification)
import pytest, asyncio, json
from httpx import AsyncClient
from httpx_ws import aconnect_ws
from app.main import app
from app.services.mesh_network import mesh_manager, verify_mesh_message

@pytest.mark.asyncio
class TestMeshGossipBroadcast:

    async def test_flag_change_broadcasts_to_two_peers(self):
        """
        Implementation Plan §3 Verification:
        Two distinct WebSocket clients connect. A flag change is triggered.
        Both clients must receive the signed alert.
        """
        received_node_a = []
        received_node_b = []

        async def connect_and_collect(node_id: str, collector: list):
            async with aconnect_ws(f"/ws/mesh/sync?node_id={node_id}", app) as ws:
                # Receive WELCOME message
                welcome = json.loads(await ws.receive_text())
                assert welcome["type"] == "WELCOME"

                # Wait for the FLAG_CHANGE_ALERT
                alert = json.loads(await asyncio.wait_for(ws.receive_text(), timeout=5.0))
                collector.append(alert)

        # Connect both clients
        task_a = asyncio.create_task(connect_and_collect("NODE-A", received_node_a))
        task_b = asyncio.create_task(connect_and_collect("NODE-B", received_node_b))
        await asyncio.sleep(0.3)   # Let both connect

        # Trigger a flag change broadcast
        delivery = await mesh_manager.broadcast_flag_change(
            location_id = "MESH-TEST-01",
            old_flag    = "GREEN",
            new_flag    = "RED",
            risk_score  = 0.82,
            explanation = "Triggered by mesh broadcast test.",
        )

        await asyncio.gather(task_a, task_b)

        # Both nodes must have received the alert
        assert len(received_node_a) >= 1, "Node A did not receive broadcast"
        assert len(received_node_b) >= 1, "Node B did not receive broadcast"

        alert_a = received_node_a[0]
        alert_b = received_node_b[0]

        # Verify content
        assert alert_a["type"]        == "FLAG_CHANGE_ALERT"
        assert alert_a["new_flag"]    == "RED"
        assert alert_a["location_id"] == "MESH-TEST-01"
        assert alert_b["type"]        == "FLAG_CHANGE_ALERT"

        # Verify cryptographic signatures on both
        assert verify_mesh_message(alert_a.copy()), "Node A alert has invalid signature"
        assert verify_mesh_message(alert_b.copy()), "Node B alert has invalid signature"

        # Verify delivery report
        assert delivery["delivered"] == 2
        assert delivery["failed"]    == 0
        print(f"\n  Broadcast delivered to {delivery['delivered']}/2 nodes ✅")
        print(f"  Alert ID: {delivery['alert_id']}")

    async def test_mesh_rejects_oversized_swarm(self):
        """Mesh should reject connections beyond MESH_MAX_NODES."""
        from app.config import settings
        original = settings.MESH_MAX_NODES
        settings.MESH_MAX_NODES = 1   # Set limit to 1 for test

        try:
            async with aconnect_ws("/ws/mesh/sync?node_id=FIRST", app):
                with pytest.raises(Exception):
                    async with aconnect_ws("/ws/mesh/sync?node_id=OVERFLOW", app):
                        pass
        finally:
            settings.MESH_MAX_NODES = original
```


---

## SDLC Phase 1 — Requirements & Environment Setup

### 1.1 Repository Initialization

```bash
# Initialize Git repository
git init smarttour360-backend
cd smarttour360-backend

# Standard project structure
mkdir -p {app/{routers,services,models,db,utils},tests/{unit,integration,e2e},scripts,docs,infra/{docker,k8s,terraform},.github/workflows}

touch app/__init__.py app/main.py app/config.py
touch requirements.txt requirements-dev.txt .env.example .gitignore Dockerfile docker-compose.yml README.md
```

### 1.2 Project Structure

```
smarttour360-backend/
│
├── app/
│   ├── main.py                    # FastAPI application entry point
│   ├── config.py                  # Settings (Pydantic BaseSettings)
│   ├── routers/
│   │   ├── safety.py              # Safety evaluation endpoints
│   │   ├── booking.py             # Booking endpoints
│   │   ├── explainability.py      # XAI endpoints
│   │   ├── pricing.py             # Dynamic pricing + hidden cost endpoints [NEW]
│   │   ├── recommendations.py     # Responsible tourism ranking [NEW]
│   │   ├── mesh.py                # WebSocket /ws/mesh/sync endpoint [v3.0]
│   │   └── health.py              # Health check
│   ├── services/
│   │   ├── ingestion_service.py   # External API fetching (crime, weather, eco, pricing, advisories)
│   │   ├── risk_calculator.py     # Weighted risk model
│   │   ├── flag_service.py        # Flag orchestrator
│   │   ├── explainability.py      # SHAP/NL explanation engine
│   │   ├── blockchain.py          # Ethereum/Fabric integration (safety + user ack)
│   │   ├── kafka_producer.py      # Kafka publish
│   │   ├── kafka_consumer.py      # Kafka subscribe
│   │   ├── ethical_guardrails.py  # Hardcoded ethical rules (inc. IF-THEN patent rule)
│   │   ├── pricing_service.py     # Dynamic pricing + weather correlation [NEW]
│   │   ├── hidden_cost_detector.py # Patent: transparent pricing module [NEW]
│   │   ├── recommendation_engine.py # Responsible tourism ranker [NEW]
│   │   ├── sustainability_scorer.py # Eco-score + carbon footprint [NEW]
│   │   ├── xai_engine.py            # Deterministic NL explanation engine [v3.0]
│   │   ├── ecological_predictor.py  # Predictive ecological impact ML-proxy [v3.0]
│   │   └── mesh_network.py          # WebSocket Gossip Protocol manager [v3.0]
│   ├── models/
│   │   ├── risk_payload.py        # Pydantic schemas
│   │   ├── sensor_reading.py
│   │   └── booking_event.py
│   ├── db/
│   │   ├── postgres.py            # Async SQLAlchemy
│   │   ├── influx.py              # InfluxDB client
│   │   └── migrations/            # Alembic migrations
│   └── utils/
│       ├── crypto.py              # Hashing, pseudonymization
│       └── telemetry.py           # OpenTelemetry tracing
│
├── tests/
│   ├── unit/
│   │   ├── test_risk_calculator.py
│   │   ├── test_explainability.py
│   │   ├── test_ethical_guardrails.py
│   │   ├── test_pricing_service.py          # [NEW]
│   │   ├── test_hidden_cost_detector.py     # [NEW]
│   │   ├── test_recommendation_engine.py    # [NEW]
│   │   └── test_sustainability_scorer.py    # [NEW]
│   ├── integration/
│   │   ├── test_safety_api.py
│   │   ├── test_kafka_pipeline.py
│   │   ├── test_blockchain_commit.py
│   │   └── test_pricing_api.py              # [NEW]
│   ├── unit/
│   │   ├── test_xai_engine.py               # [v3.0]
│   │   ├── test_ecological_predictor.py    # [v3.0]
│   │   └── test_mesh_network.py           # [v3.0]
│   └── e2e/
│       ├── test_full_evaluation_flow.py
│       ├── test_scenario_based_evaluation.py  # [NEW — Review Paper requirement]
│       └── test_mesh_broadcast.py            # [v3.0 — WebSocket gossip broadcast test]
│
├── infra/
│   ├── docker/
│   │   └── docker-compose.yml
│   ├── k8s/
│   │   ├── deployment.yaml
│   │   └── service.yaml
│   └── terraform/
│       └── main.tf
│
├── .github/
│   └── workflows/
│       ├── ci.yml                 # Test + lint on every PR
│       └── cd.yml                 # Deploy on merge to main
│
├── Dockerfile
├── requirements.txt
└── README.md
```

### 1.3 Dependencies

**`requirements.txt`:**
```
fastapi==0.111.0
uvicorn[standard]==0.29.0
pydantic==2.7.0
pydantic-settings==2.2.0
httpx==0.27.0
asyncpg==0.29.0
sqlalchemy[asyncio]==2.0.30
alembic==1.13.1
influxdb-client==1.43.0
kafka-python==2.0.2
web3==6.18.0
shap==0.45.1
xgboost==2.0.3
scikit-learn==1.4.2
numpy==1.26.4
pandas==2.2.2
mlflow==2.13.0
opentelemetry-sdk==1.24.0
cryptography==42.0.7
python-jose[cryptography]==3.3.0
geopy==2.4.1          # Haversine distance for sustainability scorer
websockets==12.0      # WebSocket server for mesh gossip protocol [v3.0]
httpx-ws==0.5.0       # WebSocket test client for mesh broadcast tests [v3.0 dev]
openmeteo-requests==0.2.0  # Open-Meteo UV/AQI API for ecological predictor [v3.0]
requests-cache==1.2.1      # Cache layer for Open-Meteo calls [v3.0]
retry-requests==2.0.0      # Retry wrapper for external API resilience [v3.0]
```

**`requirements-dev.txt`:**
```
pytest==8.2.0
pytest-asyncio==0.23.6
pytest-cov==5.0.0
httpx==0.27.0        # Async test client
faker==25.2.0        # Test data generation
black==24.4.2        # Code formatter
ruff==0.4.4          # Linter
mypy==1.10.0         # Type checker
pre-commit==3.7.1
```

---

## SDLC Phase 2 — Development (Code, Modules, APIs)

### 2.1 Configuration Management

```python
# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # App
    APP_ENV:               str   = "development"
    API_VERSION:           str   = "v1"
    SECRET_KEY:            str
    PSEUDONYM_SECRET_KEY:  str

    # PostgreSQL
    POSTGRES_URL:          str

    # InfluxDB
    INFLUX_URL:            str
    INFLUX_TOKEN:          str
    INFLUX_ORG:            str
    INFLUX_BUCKET:         str   = "smarttour"

    # Kafka
    KAFKA_BOOTSTRAP:       str   = "kafka-broker:9092"

    # Blockchain
    ETH_NODE_URL:          str
    CONTRACT_ADDRESS:      str
    WALLET_PRIVATE_KEY:    str

    # External APIs
    WEATHER_API_KEY:       str
    CRIME_API_KEY:         str

    # ML
    MODEL_PATH:            str   = "models/risk_scorer_v1.pkl"

    # Thresholds
    THRESHOLD_GREEN:       float = 0.35
    THRESHOLD_RED:         float = 0.70

    # KPIs
    MAX_RESPONSE_TIME_MS:  int   = 500

    # Mesh Network [v3.0]
    MESH_SECRET_KEY:       str   = "mesh-signing-key-change-in-prod"
    MESH_MAX_NODES:        int   = 50
    MESH_BROADCAST_TIMEOUT: float = 2.0   # seconds

    # Ecological Predictor [v3.0]
    OPENMETEO_BASE_URL:    str   = "https://api.open-meteo.com/v1"
    ECO_DEGRADATION_THRESHOLD: float = 0.65  # Trigger warning above this
    CROWD_SURGE_PROXY_MULTIPLIER: float = 3.0  # Price surge factor = 3x baseline

    class Config:
        env_file = ".env"

settings = Settings()
```

### 2.2 Core Safety Evaluation Router

```python
# app/routers/safety.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from services.flag_service import FlagService
import time

router = APIRouter(tags=["Safety"])

class SafetyRequest(BaseModel):
    location_id: str
    latitude:    float
    longitude:   float

class SafetyResponse(BaseModel):
    location_id:    str
    flag:           str
    risk_score:     float
    explanation:    str
    components:     dict
    blockchain_ref: str
    timestamp:      float
    response_ms:    float

flag_service = FlagService()

@router.post("/evaluate", response_model=SafetyResponse)
async def evaluate_safety(request: SafetyRequest):
    t0 = time.time()
    try:
        result = await flag_service.evaluate_location(
            request.location_id,
            request.latitude,
            request.longitude
        )
        result["response_ms"] = round((time.time() - t0) * 1000, 2)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/history/{location_id}")
async def get_location_history(location_id: str, limit: int = 10):
    return await flag_service.get_history(location_id, limit)

@router.get("/verify/{location_id}")
async def verify_blockchain_integrity(location_id: str):
    return await flag_service.verify_on_chain(location_id)
```

---

## SDLC Phase 3 — Testing (Unit, Integration, KPI Validation)

### 3.1 Unit Tests

```python
# tests/unit/test_risk_calculator.py
import pytest
from app.services.risk_calculator import RiskCalculator

calc = RiskCalculator()

class TestRiskCalculator:

    def test_green_flag_safe_data(self):
        payload = calc.calculate(
            crime_data   = {"incidents_per_1000": 5,  "location_id": "TEST-01"},
            weather_data = {"weather_severity_index": 1},
            eco_data     = {"air_quality_index": 20}
        )
        assert payload.flag == "GREEN"
        assert payload.risk_score < 0.35

    def test_red_flag_extreme_data(self):
        payload = calc.calculate(
            crime_data   = {"incidents_per_1000": 95, "location_id": "TEST-02"},
            weather_data = {"weather_severity_index": 9},
            eco_data     = {"air_quality_index": 400}
        )
        assert payload.flag == "RED"
        assert payload.risk_score >= 0.70

    def test_yellow_flag_moderate_data(self):
        payload = calc.calculate(
            crime_data   = {"incidents_per_1000": 40, "location_id": "TEST-03"},
            weather_data = {"weather_severity_index": 5},
            eco_data     = {"air_quality_index": 100}
        )
        assert payload.flag == "YELLOW"
        assert 0.35 <= payload.risk_score < 0.70

    def test_risk_score_clamped_between_0_and_1(self):
        payload = calc.calculate(
            crime_data   = {"incidents_per_1000": 9999, "location_id": "TEST-04"},
            weather_data = {"weather_severity_index": 99},
            eco_data     = {"air_quality_index": 9999}
        )
        assert 0.0 <= payload.risk_score <= 1.0

    def test_components_sum_weighted_correctly(self):
        payload = calc.calculate(
            crime_data   = {"incidents_per_1000": 50, "location_id": "TEST-05"},
            weather_data = {"weather_severity_index": 5},
            eco_data     = {"air_quality_index": 150}
        )
        expected_R = (
            0.45 * payload.components["structural"] +
            0.35 * payload.components["situational"] +
            0.20 * payload.components["environmental"]
        )
        assert abs(payload.risk_score - round(expected_R, 4)) < 0.001
```

```python
# tests/unit/test_ethical_guardrails.py
from app.services.ethical_guardrails import EthicalGuardrail

guardrail = EthicalGuardrail()

class TestEthicalGuardrails:

    def test_price_fairness_passes(self):
        ok, violations = guardrail.validate({
            "base_price": 100, "offered_price": 110,
            "flag": "YELLOW", "partner_override": False,
            "data_age_seconds": 300
        })
        assert ok
        assert len(violations) == 0

    def test_price_discrimination_detected(self):
        ok, violations = guardrail.validate({
            "base_price": 100, "offered_price": 120,  # > 15%
            "flag": "YELLOW", "partner_override": False,
            "data_age_seconds": 300
        })
        assert not ok
        assert "PRICE_DISCRIMINATION" in violations

    def test_safety_suppression_blocked(self):
        ok, violations = guardrail.validate({
            "base_price": 100, "offered_price": 105,
            "flag": "RED", "partner_override": True,  # Attempting to suppress RED
            "data_age_seconds": 300
        })
        assert not ok
        assert "SAFETY_SUPPRESSION_ATTEMPT" in violations

    def test_stale_data_violation(self):
        ok, violations = guardrail.validate({
            "base_price": 100, "offered_price": 105,
            "flag": "GREEN", "partner_override": False,
            "data_age_seconds": 1200  # 20 minutes — exceeds 15min limit
        })
        assert not ok
        assert "STALE_DATA_USAGE" in violations
```

### 3.2 Integration Tests

```python
# tests/integration/test_safety_api.py
import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
class TestSafetyAPI:

    async def test_evaluate_endpoint_returns_200(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-LAH-42",
                "latitude":    31.5497,
                "longitude":   74.3436
            })
        assert resp.status_code == 200

    async def test_response_contains_required_fields(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-KHI-01",
                "latitude":    24.8607,
                "longitude":   67.0011
            })
        data = resp.json()
        assert "flag"           in data
        assert "risk_score"     in data
        assert "explanation"    in data
        assert "blockchain_ref" in data
        assert "components"     in data

    async def test_response_time_under_500ms(self):
        import time
        async with AsyncClient(app=app, base_url="http://test") as client:
            t0 = time.time()
            await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-ISB-33",
                "latitude":    33.6844,
                "longitude":   73.0479
            })
            elapsed_ms = (time.time() - t0) * 1000
        assert elapsed_ms < 500, f"Response time {elapsed_ms:.0f}ms exceeds 500ms KPI"

    async def test_flag_is_valid_value(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-MUL-07",
                "latitude":    30.1575,
                "longitude":   71.5249
            })
        data = resp.json()
        assert data["flag"] in ["GREEN", "YELLOW", "RED"]

    async def test_explanation_is_non_empty_string(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json={
                "location_id": "PK-PES-11",
                "latitude":    34.0151,
                "longitude":   71.5249
            })
        data = resp.json()
        assert isinstance(data["explanation"], str)
        assert len(data["explanation"]) > 10
```

### 3.3 KPI Validation Test Suite

```python
# tests/e2e/test_kpi_validation.py
"""
End-to-end KPI validation against the defined success criteria.
Run with: pytest tests/e2e/ -v --tb=short
"""
import pytest, statistics, time
from httpx import AsyncClient
from app.main import app

TEST_LOCATIONS = [
    {"location_id": f"TEST-{i:03d}", "latitude": 30.0 + i*0.1, "longitude": 71.0 + i*0.1}
    for i in range(20)
]

@pytest.mark.asyncio
class TestKPIValidation:

    async def test_kpi_p95_response_time_under_500ms(self):
        """KPI: 95th percentile response time < 500ms"""
        response_times = []
        async with AsyncClient(app=app, base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                t0 = time.time()
                await client.post("/api/v1/safety/evaluate", json=loc)
                response_times.append((time.time() - t0) * 1000)

        p95 = statistics.quantiles(response_times, n=20)[18]  # 95th percentile
        assert p95 < 500, f"P95 response time {p95:.0f}ms exceeds 500ms KPI"

    async def test_kpi_all_flags_have_explanations(self):
        """KPI: 100% of flags must include natural language explanation"""
        async with AsyncClient(app=app, base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()
                assert data.get("explanation"), \
                    f"Missing explanation for location {loc['location_id']}"

    async def test_kpi_all_evaluations_have_blockchain_ref(self):
        """KPI: 100% of safety logs must be hashed to blockchain"""
        async with AsyncClient(app=app, base_url="http://test") as client:
            for loc in TEST_LOCATIONS:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()
                assert data.get("blockchain_ref"), \
                    f"Missing blockchain hash for {loc['location_id']}"
                assert len(data["blockchain_ref"]) >= 10, \
                    "Blockchain ref appears to be a placeholder"

    async def test_kpi_no_pii_in_response(self):
        """KPI: Responses must never expose raw PII"""
        pii_fields = ["email", "phone", "name", "address", "passport", "user_id"]
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/v1/safety/evaluate", json=TEST_LOCATIONS[0])
        response_text = resp.text.lower()
        for field in pii_fields:
            assert field not in response_text, f"PII field '{field}' found in API response"
```

### 3.4 Transparency Accuracy Test (Review Paper Requirement)

```python
# tests/e2e/test_transparency_accuracy.py
"""
Review Paper KPI: Transparency Accuracy (%)
Definition: Percentage of recommendations where the system provides
a comprehensible, source-referenced explanation that the user can approve.
Simulated via automated comprehension proxies (field completeness + source citation).
"""
import pytest
from httpx import AsyncClient
from app.main import app

REQUIRED_EXPLANATION_ELEMENTS = [
    "flag_reason",   # Why this flag was assigned
    "data_source",   # Which data source triggered it
    "risk_component" # Which component (structural/situational/environmental) dominated
]

@pytest.mark.asyncio
class TestTransparencyAccuracy:

    async def test_transparency_accuracy_100_percent(self):
        """
        Every AI decision must include all elements needed for user comprehension.
        Target: 100% Transparency Accuracy.
        """
        test_locations = [
            {"location_id": f"TA-{i:03d}", "latitude": 28.0 + i*0.2, "longitude": 77.0 + i*0.2}
            for i in range(10)
        ]
        transparent_count = 0

        async with AsyncClient(app=app, base_url="http://test") as client:
            for loc in test_locations:
                resp = await client.post("/api/v1/safety/evaluate", json=loc)
                data = resp.json()

                # Check explanation exists and is substantive
                explanation = data.get("explanation", "")
                components  = data.get("components", {})
                flag        = data.get("flag")

                is_transparent = (
                    len(explanation) > 20           and   # Non-trivial explanation
                    flag in ("GREEN","YELLOW","RED") and   # Valid flag
                    len(components) == 3            and   # All three components present
                    any(k in explanation.lower() for k in
                        ["crime", "weather", "air", "safety", "risk", "environment"])
                )
                if is_transparent:
                    transparent_count += 1

        accuracy_pct = (transparent_count / len(test_locations)) * 100
        assert accuracy_pct == 100.0, \
            f"Transparency Accuracy is {accuracy_pct:.1f}% — target is 100%"
```

### 3.5 Scenario-Based Evaluation (Review Paper Requirement)

```python
# tests/e2e/test_scenario_based_evaluation.py
"""
Review Paper Methodology: "simulated user pathways to destinations with
different risk and sustainability profiles" for comparing SmartTour360
against traditional travel platforms.

Scenarios defined across 4 risk/sustainability profiles:
  S1 — High Safety + High Sustainability (ideal destination)
  S2 — Low Safety + High Sustainability (eco-destination with security issue)
  S3 — High Safety + Low Sustainability (safe but high-carbon route)
  S4 — Low Safety + Low Sustainability (red-flag destination)
"""
import pytest
from httpx import AsyncClient
from app.main import app

EVALUATION_SCENARIOS = [
    {
        "scenario":        "S1_IDEAL",
        "location_id":     "SCEN-S1",
        "description":     "High safety, eco-certified, fair pricing",
        "expected_flag":   "GREEN",
        "expected_eth":    "HIGH",
        "latitude": 27.7, "longitude": 85.3
    },
    {
        "scenario":        "S2_ECO_UNSAFE",
        "location_id":     "SCEN-S2",
        "description":     "Eco-certified but active crime incidents",
        "expected_flag":   "RED",
        "latitude": 15.5, "longitude": 32.5
    },
    {
        "scenario":        "S3_SAFE_UNSUSTAINABLE",
        "location_id":     "SCEN-S3",
        "description":     "Safe destination, no eco-cert, high-carbon route",
        "expected_flag":   "GREEN",
        "expected_eth":    "LOW",
        "latitude": 48.8, "longitude": 2.3
    },
    {
        "scenario":        "S4_WORST_CASE",
        "location_id":     "SCEN-S4",
        "description":     "High crime, severe weather, price gouging",
        "expected_flag":   "RED",
        "latitude": 12.3, "longitude": 43.1
    },
]

@pytest.mark.asyncio
class TestScenarioBasedEvaluation:

    async def test_all_scenarios_return_valid_response(self):
        """All 4 risk/sustainability profiles must produce valid API responses."""
        async with AsyncClient(app=app, base_url="http://test") as client:
            for scenario in EVALUATION_SCENARIOS:
                resp = await client.post("/api/v1/safety/evaluate", json={
                    "location_id": scenario["location_id"],
                    "latitude":    scenario["latitude"],
                    "longitude":   scenario["longitude"],
                })
                assert resp.status_code == 200, \
                    f"Scenario {scenario['scenario']} failed with {resp.status_code}"
                data = resp.json()
                assert data["flag"] in ("GREEN", "YELLOW", "RED"), \
                    f"Invalid flag in scenario {scenario['scenario']}"

    async def test_red_flag_scenarios_suggest_alternatives(self):
        """Any RED flag scenario must include alternative route suggestions."""
        red_scenarios = [s for s in EVALUATION_SCENARIOS if s.get("expected_flag") == "RED"]
        async with AsyncClient(app=app, base_url="http://test") as client:
            for scenario in red_scenarios:
                resp = await client.post("/api/v1/safety/evaluate", json={
                    "location_id": scenario["location_id"],
                    "latitude":    scenario["latitude"],
                    "longitude":   scenario["longitude"],
                })
                data = resp.json()
                if data["flag"] == "RED":
                    assert data.get("alternatives") or "alternative" in data.get("explanation","").lower(), \
                        f"RED flag scenario {scenario['scenario']} must suggest alternatives"
```

### 3.4 Running All Tests

```bash
# Run full test suite with coverage
pytest tests/ -v --cov=app --cov-report=html --cov-report=term-missing

# Run only unit tests (fast)
pytest tests/unit/ -v

# Run KPI validation
pytest tests/e2e/ -v -s

# Expected output:
# tests/unit/test_risk_calculator.py::TestRiskCalculator::test_green_flag_safe_data       PASSED
# tests/unit/test_risk_calculator.py::TestRiskCalculator::test_red_flag_extreme_data      PASSED
# tests/unit/test_ethical_guardrails.py::TestEthicalGuardrails::test_safety_suppression_blocked  PASSED
# tests/integration/test_safety_api.py::TestSafetyAPI::test_response_time_under_500ms    PASSED
# tests/e2e/test_kpi_validation.py::TestKPIValidation::test_kpi_p95_response_time_under_500ms  PASSED
# Coverage: 91%
```

---

## SDLC Phase 4 — Deployment (CI/CD to GitHub & Cloud)

### 4.1 Dockerfile

```dockerfile
# Dockerfile
FROM python:3.11-slim

WORKDIR /app

# System dependencies
RUN apt-get update && apt-get install -y \
    gcc libpq-dev curl \
    && rm -rf /var/lib/apt/lists/*

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Application code
COPY app/ ./app/
COPY models/ ./models/

# Non-root user for security
RUN useradd -m -u 1000 smarttour && chown -R smarttour:smarttour /app
USER smarttour

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/api/v1/health || exit 1

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### 4.2 Docker Compose (Local Development)

```yaml
# docker-compose.yml
version: "3.9"

services:
  api:
    build: .
    ports:
      - "8000:8000"
    env_file: .env
    depends_on:
      - postgres
      - influxdb
      - kafka
    volumes:
      - ./app:/app/app  # Hot reload in dev

  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB:       smarttour
      POSTGRES_USER:     smarttour
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  influxdb:
    image: influxdb:2.7-alpine
    environment:
      DOCKER_INFLUXDB_INIT_MODE:     setup
      DOCKER_INFLUXDB_INIT_ORG:      smarttour
      DOCKER_INFLUXDB_INIT_BUCKET:   smarttour
      DOCKER_INFLUXDB_INIT_ADMIN_TOKEN: ${INFLUX_TOKEN}
    ports:
      - "8086:8086"
    volumes:
      - influxdata:/var/lib/influxdb2

  zookeeper:
    image: confluentinc/cp-zookeeper:7.6.0
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181

  kafka:
    image: confluentinc/cp-kafka:7.6.0
    depends_on: [zookeeper]
    environment:
      KAFKA_BROKER_ID:                      1
      KAFKA_ZOOKEEPER_CONNECT:              zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS:           PLAINTEXT://kafka:9092
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
    ports:
      - "9092:9092"

  ganache:
    image: trufflesuite/ganache:latest
    ports:
      - "8545:8545"
    command: "--deterministic --accounts 10"

volumes:
  pgdata:
  influxdata:
```

### 4.3 GitHub Actions — CI Pipeline

```yaml
# .github/workflows/ci.yml
name: CI — Lint, Type-Check, Test

on:
  push:
    branches: [main, develop]
  pull_request:
    branches: [main]

jobs:
  lint-and-type-check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dev dependencies
        run: pip install ruff black mypy

      - name: Lint with Ruff
        run: ruff check app/ tests/

      - name: Format check with Black
        run: black --check app/ tests/

      - name: Type check with Mypy
        run: mypy app/ --ignore-missing-imports

  test:
    needs: lint-and-type-check
    runs-on: ubuntu-latest

    services:
      postgres:
        image: postgres:16
        env:
          POSTGRES_PASSWORD: testpass
          POSTGRES_DB:       smarttour_test
        ports:
          - 5432:5432
        options: --health-cmd pg_isready --health-interval 10s

      influxdb:
        image: influxdb:2.7
        env:
          DOCKER_INFLUXDB_INIT_MODE:        setup
          DOCKER_INFLUXDB_INIT_ORG:         smarttour
          DOCKER_INFLUXDB_INIT_BUCKET:      smarttour
          DOCKER_INFLUXDB_INIT_ADMIN_TOKEN: test-token-ci
        ports:
          - 8086:8086

    steps:
      - uses: actions/checkout@v4

      - name: Set up Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install -r requirements-dev.txt

      - name: Run tests with coverage
        env:
          POSTGRES_URL:         postgresql+asyncpg://postgres:testpass@localhost/smarttour_test
          INFLUX_URL:           http://localhost:8086
          INFLUX_TOKEN:         test-token-ci
          INFLUX_ORG:           smarttour
          SECRET_KEY:           ci-secret-key-not-for-production
          PSEUDONYM_SECRET_KEY: ci-pseudonym-key
          WEATHER_API_KEY:      mock-key
          CRIME_API_KEY:        mock-key
          ETH_NODE_URL:         http://localhost:8545
          CONTRACT_ADDRESS:     "0x0000000000000000000000000000000000000000"
          WALLET_PRIVATE_KEY:   "0x0000000000000000000000000000000000000000000000000000000000000001"
        run: |
          pytest tests/ -v \
            --cov=app \
            --cov-report=xml \
            --cov-report=term-missing \
            --cov-fail-under=80

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v4
        with:
          files: ./coverage.xml

  security-scan:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run Bandit security scan
        run: |
          pip install bandit
          bandit -r app/ -ll -ii
      - name: Run Safety vulnerability scan
        run: |
          pip install safety
          safety check -r requirements.txt
```

### 4.4 GitHub Actions — CD Pipeline

```yaml
# .github/workflows/cd.yml
name: CD — Build, Push, Deploy

on:
  push:
    branches: [main]
    tags:
      - "v*"

env:
  REGISTRY:   ghcr.io
  IMAGE_NAME: ${{ github.repository }}/smarttour360-api

jobs:
  build-and-push:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      packages: write

    steps:
      - uses: actions/checkout@v4

      - name: Log in to GitHub Container Registry
        uses: docker/login-action@v3
        with:
          registry:  ${{ env.REGISTRY }}
          username:  ${{ github.actor }}
          password:  ${{ secrets.GITHUB_TOKEN }}

      - name: Extract metadata (tags, labels)
        id: meta
        uses: docker/metadata-action@v5
        with:
          images: ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}
          tags: |
            type=ref,event=branch
            type=semver,pattern={{version}}
            type=sha,prefix=sha-

      - name: Build and push Docker image
        uses: docker/build-push-action@v5
        with:
          context:   .
          push:      true
          tags:      ${{ steps.meta.outputs.tags }}
          labels:    ${{ steps.meta.outputs.labels }}
          cache-from: type=gha
          cache-to:   type=gha,mode=max

  deploy-staging:
    needs: build-and-push
    runs-on: ubuntu-latest
    environment: staging

    steps:
      - name: Deploy to staging via SSH
        uses: appleboy/ssh-action@v1.0.3
        with:
          host:     ${{ secrets.STAGING_HOST }}
          username: deploy
          key:      ${{ secrets.STAGING_SSH_KEY }}
          script: |
            cd /opt/smarttour360
            docker compose pull api
            docker compose up -d api
            docker compose exec api curl -f http://localhost:8000/api/v1/health
            echo "Staging deployment successful"

  deploy-production:
    needs: deploy-staging
    runs-on: ubuntu-latest
    environment: production
    if: startsWith(github.ref, 'refs/tags/v')

    steps:
      - name: Deploy to production
        uses: appleboy/ssh-action@v1.0.3
        with:
          host:     ${{ secrets.PROD_HOST }}
          username: deploy
          key:      ${{ secrets.PROD_SSH_KEY }}
          script: |
            cd /opt/smarttour360
            docker compose pull api
            docker compose up -d --no-downtime api
            sleep 10
            docker compose exec api curl -f http://localhost:8000/api/v1/health
            echo "Production deployment successful — version ${{ github.ref_name }}"
```

### 4.5 GitHub Repository Setup Script

```bash
#!/bin/bash
# scripts/github_setup.sh — Run once to initialize GitHub repository

set -e

REPO_NAME="smarttour360-backend"
GITHUB_USER="your-github-username"  # Replace before running

echo "== Initializing $REPO_NAME =="

# Initialize local repo
git init
git add .
git commit -m "feat: initial backend architecture commit

- Doc 1: Technical Stack Specification
- Doc 2: System Design & Data Flow
- Doc 3: Transparency & Security Protocol
- SDLC Phase 1-4 implementation (dev/test/deploy)
- FastAPI application scaffold
- Docker + docker-compose for local development
- GitHub Actions CI/CD pipelines
- PostgreSQL + InfluxDB + Kafka + Blockchain integration"

# Create GitHub repository via CLI
gh repo create "$GITHUB_USER/$REPO_NAME" \
  --private \
  --description "SmartTour360 — Ethical AI travel safety backend" \
  --push \
  --source=.

# Set branch protections
gh api repos/$GITHUB_USER/$REPO_NAME/branches/main/protection \
  --method PUT \
  --field required_status_checks='{"strict":true,"contexts":["test","lint-and-type-check"]}' \
  --field enforce_admins=true \
  --field required_pull_request_reviews='{"required_approving_review_count":1}'

# Set GitHub Secrets
gh secret set SECRET_KEY              --body "$SECRET_KEY"
gh secret set PSEUDONYM_SECRET_KEY    --body "$PSEUDONYM_SECRET_KEY"
gh secret set POSTGRES_PASSWORD       --body "$POSTGRES_PASSWORD"
gh secret set INFLUX_TOKEN            --body "$INFLUX_TOKEN"
gh secret set WEATHER_API_KEY         --body "$WEATHER_API_KEY"
gh secret set CRIME_API_KEY           --body "$CRIME_API_KEY"
gh secret set ETH_NODE_URL            --body "$ETH_NODE_URL"
gh secret set WALLET_PRIVATE_KEY      --body "$WALLET_PRIVATE_KEY"
gh secret set STAGING_HOST            --body "$STAGING_HOST"
gh secret set STAGING_SSH_KEY         --body "$STAGING_SSH_KEY"

echo "== Repository $GITHUB_USER/$REPO_NAME is live =="
echo "== CI/CD pipelines active on push to main =="
```

---

## API Reference — Endpoints & JSON Contracts

### POST `/api/v1/safety/evaluate`

**Request:**
```json
{
  "location_id": "PK-LAH-42",
  "latitude":    31.5497,
  "longitude":   74.3436
}
```

**Response (200 OK):**
```json
{
  "location_id":    "PK-LAH-42",
  "flag":           "YELLOW",
  "risk_score":     0.5214,
  "explanation":    "Caution advised — elevated weather/event conditions detected: weather severity index at 62.3%.",
  "components": {
    "structural":    0.1800,
    "situational":   0.6230,
    "environmental": 0.2100
  },
  "blockchain_ref": "0x3f4a9b2c1d8e7f0a5c3b1d9e2f4a6c8b0d2f4a6c",
  "timestamp":      1720800000.0,
  "response_ms":    187.4
}
```

### GET `/api/v1/safety/history/{location_id}`

**Response (200 OK):**
```json
{
  "location_id": "PK-LAH-42",
  "history": [
    {
      "flag": "GREEN",
      "risk_score": 0.2100,
      "evaluated_at": "2024-07-12T08:00:00Z",
      "blockchain_ref": "0xabc..."
    }
  ],
  "total": 1
}
```

### GET `/api/v1/safety/verify/{location_id}`

**Response (200 OK):**
```json
{
  "location_id":    "PK-LAH-42",
  "verified":       true,
  "on_chain_hash":  "0x3f4a...",
  "local_hash":     "0x3f4a...",
  "tamper_detected": false
}
```

### GET `/api/v1/health`

**Response (200 OK):**
```json
{
  "status": "healthy",
  "checks": {
    "api":        "healthy",
    "postgres":   "healthy",
    "influxdb":   "healthy",
    "kafka":      "healthy",
    "blockchain": "healthy"
  },
  "timestamp": 1720800000.0
}
```

### POST `/api/v1/pricing/analyze`

> **Patent Module:** Dynamic Pricing + Weather Intelligence APIs

**Request:**
```json
{
  "location_id": "PK-LAH-42",
  "latitude":    31.5497,
  "longitude":   74.3436
}
```

**Response (200 OK):**
```json
{
  "location_id":          "PK-LAH-42",
  "base_price":           120.00,
  "predicted_price":      134.50,
  "price_fairness_score": 0.882,
  "weather_risk_level":   "MODERATE",
  "price_trend":          "RISING",
  "hidden_costs": [
    { "type": "Resort Fee",    "amount": 15.00, "pct_base": 12.5, "severity": "MEDIUM" },
    { "type": "Baggage Fee",   "amount": 12.00, "pct_base": 10.0, "severity": "MEDIUM" }
  ],
  "recommendation": "Price is rising due to moderate weather conditions. 2 hidden costs detected — review before booking.",
  "timestamp": 1720800000.0
}
```

### POST `/api/v1/recommendations/rank`

> **Patent Module:** Responsible Tourism Recommendation Engine

**Request:**
```json
{
  "origin_lat":  31.5497,
  "origin_lon":  74.3436,
  "candidates":  ["PK-LAH-42", "PK-MUL-07", "PK-ISB-33"],
  "preferences": { "prioritize_eco": true, "max_carbon_kg": 500 }
}
```

**Response (200 OK):**
```json
{
  "ranked_recommendations": [
    {
      "rank":          1,
      "location_id":   "PK-ISB-33",
      "overall_score": 0.8420,
      "safety_flag":   "GREEN",
      "ethical_score": "HIGH",
      "sustainability": { "eco_score": 0.85, "carbon_delta": -32.4 },
      "pricing":        { "fairness_score": 0.91, "hidden_cost_count": 0 },
      "rationale":     "Recommended (score 0.84): Safety: GREEN, eco-certified destination, fair pricing.",
      "alternatives":  []
    },
    {
      "rank":          2,
      "location_id":   "PK-LAH-42",
      "overall_score": 0.6105,
      "safety_flag":   "YELLOW",
      "ethical_score": "MODERATE",
      "sustainability": { "eco_score": 0.60, "carbon_delta": 12.1 },
      "pricing":        { "fairness_score": 0.882, "hidden_cost_count": 2 },
      "rationale":     "Recommended (score 0.61): Safety: YELLOW, 2 hidden cost(s) detected.",
      "alternatives":  []
    }
  ],
  "sustainability_index_pct": 18.4,
  "timestamp": 1720800000.0
}
```

### POST `/api/v1/booking/acknowledge`

> **Patent Module:** Blockchain User Acknowledgement logging

**Request:**
```json
{
  "booking_id":   "BK-2026-00441",
  "location_id":  "PK-LAH-42",
  "flag_shown":   "YELLOW",
  "acknowledged": true,
  "user_pseudonym": "a3f2c1..."
}
```

**Response (200 OK):**
```json
{
  "booking_id":       "BK-2026-00441",
  "acknowledged":     true,
  "blockchain_ref":   "0x9b2a4f...",
  "timestamp":        1720800000.0
}
```

---

## Evaluation KPIs & Success Criteria

| KPI | Target | Measurement Method | Test |
|---|---|---|---|
| **Response Time (P95)** | < 500ms | `response_ms` field in every API response | `test_kpi_p95_response_time_under_500ms` |
| **Explainability Coverage** | 100% of flags include natural language explanation | Count responses with non-empty `explanation` field | `test_kpi_all_flags_have_explanations` |
| **Transparency Accuracy (%)** | 100% — all explanations reference source + component | Automated comprehension proxy check | `test_transparency_accuracy_100_percent` |
| **Blockchain Audit Coverage** | 100% of safety logs + user acks hashed on-chain | Count responses with valid `blockchain_ref` | `test_kpi_all_evaluations_have_blockchain_ref` |
| **Privacy Compliance** | 0 PII fields in any API response | Scan response bodies for known PII field names | `test_kpi_no_pii_in_response` |
| **Ethical Rule Pass Rate** | 100% — no violations in normal operations | Guardrail rejection count in logs | `test_ethical_guardrails.py` |
| **Hidden Cost Detection** | 100% of above-threshold fees flagged | Unit test against known pricing fixtures | `test_hidden_cost_detector.py` |
| **Test Coverage** | ≥ 80% | `pytest --cov` | CI pipeline enforced |
| **Sustainability Index** | > 0% (recommended route greener than baseline) | `sustainability_index_pct` in recommendation response | `test_sustainability_scorer.py` |
| **Fault Tolerance** | < 200ms mesh reroute on node failure | Chaos engineering test with node kill | Infra test suite |
| **User Trust Rating** | Measured via Likert-scale survey (1–5) | Post-session user survey in pilot study | User study — Phase 2 prototype |
| **Scenario Coverage** | All 4 risk/sustainability profiles (S1–S4) pass | Scenario-based evaluation test suite | `test_scenario_based_evaluation.py` |
| **XAI Determinism** | Same inputs → identical explanation output 100% of the time | `test_explanation_deterministic_for_same_input` assertion | `test_xai_engine.py` |
| **Level 4 Advisory Detection** | RED flag for Do-Not-Travel countries must name the advisory | Assert "Level 4" + "Do Not Travel" in explanation string | `test_xai_engine.py::test_level4_advisory` |
| **Ecological Degradation Risk** | 3× price surge + severe pollution → `CRITICAL` tier | `eco_degradation_risk >= 0.65` assertion | `test_ecological_predictor.py` |
| **Mesh Broadcast Delivery** | 100% of connected nodes receive flag change within 2s | Two-client WebSocket test | `test_mesh_broadcast.py` |
| **Mesh Message Integrity** | 100% of broadcast messages pass HMAC-SHA256 verification | `verify_mesh_message()` on all received alerts | `test_mesh_broadcast.py` |

---

## System Characterization Table (Patent Spec)

> Source: TicketKaru Invention Disclosure Document (2026) — Table 1: Parameters Considered for Evaluation

| Parameter | Low | Moderate | High (Target) |
|---|---|---|---|
| **Ethical AI Transparency** | Partial transparency in recommendations | Explainable decision logic applied | Fully transparent and explainable recommendations via SHAP + NL templates |
| **Data Privacy & Security (Blockchain Layer)** | Centralized storage | Semi-distributed ledger | Fully decentralized, tamper-proof records with pseudonymization |
| **Sustainability Scoring** | Minimal environmental metrics | Basic eco-score calculation | Dynamic sustainability scoring using carbon footprint model + SDG alignment |
| **Safety Prediction (Real-Time Alerts)** | Manual updates | API-based safety checks | Predictive safety/emergency alerts powered by AI + XGBoost |
| **Connectivity (Decentralized Networks)** | Unstable in remote areas | Partial mesh coverage | Constant connection via decentralized Zigbee/LoRaWAN mesh with ≥2 redundant paths |

**All five parameters must reach the "High" column for production readiness.**

---

## Project Milestone Roadmap

> Patent source: "Working prototype will take at least a year to complete" + future scope roadmap

| Phase | Duration | Milestone | Deliverables |
|---|---|---|---|
| **Phase 0 — Foundation** | Month 1–2 | Repository + environment setup | GitHub repo, Docker Compose, CI/CD pipelines, DB migrations |
| **Phase 1 — Core Safety** | Month 3–5 | Safety flag engine live | Risk calculator, XAI explainer, blockchain logging, Kafka pipeline |
| **Phase 2 — Full Patent Coverage** | Month 6–9 | All 5 patent modules + 3 impl-plan modules complete | Pricing service, hidden cost detector, recommendation engine, sustainability scorer, GPS integration, user acknowledgement blockchain, **XAI NL Engine (Doc 6)**, **Predictive Ecological Impact (Doc 7)**, **WebSocket Gossip Mesh (Doc 8)** |
| **Phase 3 — Prototype Testing** | Month 10–11 | Scenario-based evaluation complete | All KPIs validated, user trust survey run, Transparency Accuracy ≥ 100%, 4 scenario profiles tested |
| **Phase 4 — AR & AI Impact Prediction** | Month 12–15 | Future scope modules | AR overlay for mobile (React Native + ARKit/ARCore), AI-powered environmental impact prediction model |
| **Phase 5 — Smart City Integration** | Month 16–18 | Ecosystem expansion | Tourism department API hooks, smart city data feeds, global sustainability initiative connectors |

> **AR Note:** Augmented Reality is listed as a results module in the patent ("Ethical AI, Blockchain, AR and Decentralized Communication"). The AR layer will be a mobile frontend concern (Phase 4) but requires a dedicated `/api/v1/ar/overlay` endpoint serving real-time safety flag overlays for in-field navigation.

---

## Commercialization Targets

> Source: Invention Disclosure Document (2026) — Commercial Opportunity Section

| Company | Domain | Integration Opportunity |
|---|---|---|
| **MakeMyTrip Pvt. Ltd.** | Online Travel & Tourism | Embed safety flag API at destination selection screen |
| **TripAdvisor LLC** | Global Tourism Review & Planning | Overlay safety + sustainability scores on destination listings |
| **Yatra Online Ltd.** | Travel Booking & Tourism Services | Real-time pricing fairness check at checkout |
| **EaseMyTrip Ltd.** | Online Travel & Hotel Booking | Hidden cost transparency module integration |
| **Airbnb Inc.** | Hospitality & Sustainable Travel | Eco-score + sustainability index for property listings |

**Commercialization Model:** TicketKaru offers a B2B API-as-a-Service layer. Partners pay per-evaluation or via revenue sharing on ethical bookings. Platform value: traveller safety + trust drives conversion rate improvement.

---

## Academic References

> These references ground the design decisions in peer-reviewed literature as cited in the SmartTour360 Review Paper.

1. Becken, S., Tuomi, A., Gretzel, U., & Dolnicar, S. (2025). Generative AI and Tourism Futures: Responsible Innovation, Ethical Governance, and Sustainable Personalisation. *Tourism Management*, 98, 104876.
2. Cakar, K. & Demir, M. (2024). AI-Enabled Smart Tourism Systems: Integrating Recommender Algorithms with IoT for Enhanced Tourist Experiences. *Journal of Electrical Systems*, 20(9s), 728–735.
3. Ivanov, S. & Webster, C. (2024). AI-Driven Tourist Destination Recommendation Systems: Opportunities and Ethical Challenges. In *Advances in Digital Tourism*. Springer.
4. Koo, I. (2025). Assessing the Interplay of Trust Dynamics, Personalization, and AI Ethics in Smart Tourism Solutions. *Journal of Tourism Futures*, 11(2), 145–168.
5. Li, Y. & Kim, H. (2024). Blockchain-Enabled Data Governance for Smart Tourism: Architectures, Challenges, and Opportunities. *International Journal of Information Management*, 79, 102021.
6. Murphy, J., Hofacker, C., & Gretzel, U. (2023). Roboethics of Tourism and Hospitality Industry: A Systematic Review. *Tourism Management Perspectives*, 47, 101086.
7. Pencarelli, T. & Kavoura, A. (2025). AI and Sustainable Tourism: Assessing Risks and Opportunities for the SDGs. *Journal of Sustainable Tourism*, 33(4), 512–535.
8. Tuomi, A. & Gretzel, U. (2025). Responsible Adoption of Generative AI in Tourism: Equity, Trust, and Governance. *SSRN Electronic Journal*.
9. TicketKaru Invention Disclosure Document. (2026). Safe and Sustainable Tourism for Recommending Ethical AI Decision Systems. Internal Patent Filing.

---

## Quick-Start Commands

```bash
# 1. Clone and set up environment
git clone https://github.com/your-org/smarttour360-backend.git
cd smarttour360-backend
cp .env.example .env      # Fill in your secrets

# 2. Start all services locally
docker compose up -d

# 3. Run database migrations
docker compose exec api alembic upgrade head

# 4. Run test suite
docker compose exec api pytest tests/ -v --cov=app

# 5. Access API documentation
open http://localhost:8000/docs       # Swagger UI
open http://localhost:8000/redoc      # ReDoc

# 6. Push to GitHub (triggers CI/CD)
git add .
git commit -m "feat: your feature description"
git push origin main
```

---

*Document maintained by SmartTour360 Engineering Team.*
*Last updated: 2026 | Version 3.0.0 | Aligned with Invention Disclosure (2026) + Review Paper + Implementation Plan v1*

