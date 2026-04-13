# SmartTour360: Ethical AI Travel Safety Engine

> **A comprehensive explanation of the SmartTour360 ecosystem.**  
> Aligned with Patent Pillars: Ethical AI, Decentralized Trust, Real-Time Awareness, Dynamic Pricing, and Responsible Tourism.

---

## 🏗️ Project Vision
SmartTour360 is a high-performance backend (FastAPI) and administrative ecosystem (Django) designed to revolutionize travel safety and sustainability. It provides real-time risk assessments, transparent AI explanations (XAI), and decentralized audit trails, ensuring every travel decision is ethical, traceable, and grounded in live data.

---

## 🌟 Core Technical Pillars

### 1. Ethical AI & Explainability (XAI)
- **Engine:** XGBoost Classifier trained on historical safety scenarios.
- **Transparency:** Every risk score is accompanied by a **SHAP (SHapley Additive exPlanations)** breakdown, explaining *exactly* why a location was flagged (e.g., "High UV index contributing +15% to risk").
- **Guardrails:** Hard-coded ethical rules prevent revenue-bias or data staleness from affecting safety ratings.
- **Key Files:** [risk_calculator.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/risk_calculator.py), [explainability.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/explainability.py).

### 2. Real-Time Data Ingestion
- **Parallel Processing:** Uses `asyncio.gather` to pull from 6 APIs simultaneously (Open-Meteo, OpenAQ, GNews, etc.) with a strict 4s timeout.
- **Threat Intelligence:** A static baseline of country-level risks (FCDO/State Dept) supplements live news when data is sparse.
- **Key Files:** [ingestion_service.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/ingestion_service.py), [threat_intelligence.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/threat_intelligence.py).

### 3. Decentralized Trust & Audit
- **Blockchain Ledger:** SHA-256 hashes of every safety evaluation are committed to an Ethereum smart contract (`SafetyAuditLedger.sol`).
- **Informed Consent:** When a user acknowledges a risk (RED/YELLOW) to proceed with booking, their pseudonymized acknowledgement is recorded on-chain.
- **Key Files:** [blockchain.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/blockchain.py), [SafetyAuditLedger.sol](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/contracts/SafetyAuditLedger.sol).

### 4. Dynamic Pricing & Sustainability
- **Fairness Scoring:** Detects 6 common "hidden fees" (resort fees, fuel surcharges, etc.) and provides a Fairness Index.
- **Flight Scraper:** Uses `fast-flights` to scrape real-time Google Flights data for accurate pricing and CO₂ estimates.
- **Sustainability Index:** Calculates CO₂ savings based on travel mode (flight, car, bus, train) and rewards eco-friendly choices.
- **Key Files:** [pricing_service.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/pricing_service.py), [amadeus_client.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/amadeus_client.py), [sustainability_scorer.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/sustainability_scorer.py).

### 5. Edge Connectivity (Mesh Network)
- **P2P Syncing:** A WebSocket-based mesh network allows nodes to broadcast urgent flag changes (e.g., sudden weather events) with HMAC-SHA256 signatures for tamper-proof delivery.
- **Key Files:** [mesh_network.py](file:///c:/Users/Intel/Downloads/backendsmart/smarttour360-backend/app/services/mesh_network.py).

---

## 🛠️ System Components

### Backend (FastAPI)
The core API service, handling all high-frequency requests.
- **Location:** `app/`
- **Docs:** `/docs` (Swagger) or `/redoc` (ReDoc)

### Admin Panel (Django)
A dedicated interface for administrators to manage safety data and view system-wide audits.
- **Location:** `django_admin_panel/`
- **Database:** `smarttour_v3.db` (SQLite)

### IoT & Streaming (Kafka)
Handles high-volume sensor data (Weather, AQI) through a producer/consumer pattern.
- **Location:** `app/services/kafka_producer.py`, `app/services/kafka_consumer.py`

---

## 🔒 Security & Privacy
- **Anonymity:** Uses HMAC-SHA256 pseudonymization for user consent logs on the blockchain. No PII is stored on-chain.
- **Integrity:** `verify_integrity` endpoint allows users to check if a safety hash matches the blockchain record.

---

## 🔄 Core Workflow
1. **User Request:** Call `/api/v1/safety/evaluate` with coordinates.
2. **Ingest:** System scrapes 6+ APIs and local threat DB in parallel.
3. **Analyze:** XGBoost evaluates risk; SHAP generates the explanation.
4. **Guardrail:** Ethical rules validate the output.
5. **Commit:** Hash is sent to Blockchain; IoT event is sent to Kafka.
6. **Respond:** User receives risk flag, score, explanation, and blockchain ref.

---

## 🚄 Quick Start
```bash
# Setup Environment
cp .env.example .env

# Start All Services (Docker)
docker compose up -d

# Initialize Database & Train AI
docker compose exec api python -c "import asyncio; from app.db.postgres import Base, engine; asyncio.run(engine.begin())"
docker compose exec api python scripts/train_model.py

# Test API
curl -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{"location_id": "ND-HQ-2026", "latitude": 28.6139, "longitude": 77.2090}'
```

---
*SmartTour360 Engineering · v2.1.0 · 2026*
