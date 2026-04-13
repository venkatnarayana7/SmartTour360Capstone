# SmartTour360 Backend

> **Ethical AI travel safety engine.** Every safety decision is traceable, explainable, and tamper-proof in under 500ms.
>
> Aligned with TicketKaru Invention Disclosure (2026) and Review Paper: *"Safe and Sustainable Tourism using Ethical AI Decision Systems"*

---

## What We Built

SmartTour360 is a Python FastAPI backend that powers an intelligent travel booking assistant. It gives travellers real-time safety flags, transparent AI explanations, dynamic pricing analysis, and sustainability scores — all underpinned by decentralized blockchain audit trails.

**Five Patent Pillars implemented:**

| Pillar | What it does | Key file |
|--------|-------------|----------|
| Ethical AI | XGBoost safety scoring + SHAP explanations | `services/risk_calculator.py`, `services/explainability.py` |
| Decentralized Trust | Ethereum on-chain audit + user consent records | `contracts/SafetyAuditLedger.sol`, `services/blockchain.py` |
| Real-Time Awareness | Kafka IoT streaming + 6 live public APIs | `services/ingestion_service.py`, `services/kafka_producer.py` |
| Dynamic Pricing | Weather-correlated price analysis + hidden cost detection | `services/pricing_service.py`, `services/hidden_cost_detector.py` |
| Responsible Tourism | Eco-score ranking + CO₂ sustainability index | `services/recommendation_engine.py`, `services/sustainability_scorer.py` |

---

## Free Real-Time APIs Used

All data sources are free — no paid API subscription required to run the core system.

| Signal | API | Key Needed? |
|--------|-----|------------|
| 🌤️ Weather + WMO weathercode | [Open-Meteo](https://open-meteo.com) | ❌ None |
| 🌿 Air Quality (PM2.5/PM10) | [OpenAQ](https://openaq.org) | ❌ None |
| 🌍 Country/Region Info | [RestCountries](https://restcountries.com) | ❌ None |
| 🗺️ Reverse Geocoding | [Nominatim (OpenStreetMap)](https://nominatim.openstreetmap.org) | ❌ None |
| 📰 Travel Safety Alerts | [GNews](https://gnews.io) | ✅ Free tier key |
| ☀️ UV Index | [OpenUV](https://www.openuv.io) | ✅ Free tier key |

---

## How It Works

### Safety Evaluation Pipeline (`POST /api/v1/safety/evaluate`)

```
Request (lat, lon, location_id)
       │
       ▼
IngestionService ──► 6 APIs in parallel (asyncio.gather, 4s timeout)
       │
       ▼
RiskCalculator ──► R = 0.45·S_structural + 0.35·S_situational + 0.20·S_environmental
       │                   (crime/alerts)         (WMO weathercode)     (AQI + UV)
       │
       ▼
XAIExplainer ──► NL template per flag + data source citation
       │
       ▼
BlockchainService ──► SHA-256 hash committed to SafetyAuditLedger.sol (Ethereum)
       │
       ▼
Response: { flag, risk_score, explanation, blockchain_ref, components, response_ms }
```

**Flag thresholds:**
- 🟢 **GREEN** — `risk_score < 0.35` — Safe to travel
- 🟡 **YELLOW** — `0.35 ≤ risk_score < 0.70` — Caution advised
- 🔴 **RED** — `risk_score ≥ 0.70` — Travel not recommended + alternatives provided

### Dynamic Pricing (`POST /api/v1/pricing/analyze`)
Uses Open-Meteo weathercode to model surge pricing. Runs `HiddenCostDetector` over 6 fee patterns (resort fee, fuel surcharge, cancellation fee, baggage fee, booking fee, hidden tax). Returns `price_fairness_score` (0–1) and natural-language recommendation.

### Responsible Tourism Ranking (`POST /api/v1/recommendations/rank`)
For each candidate destination, runs a live safety evaluation then scores it across 4 pillars:
- Safety 40% + Sustainability 25% + Ethics 20% + Pricing 15%

`SustainabilityIndex(%) = ( (Baseline_CO₂ − Recommended_CO₂) / Baseline_CO₂ ) × 100`

CO₂ per mode (g/km): flight=255, car=171, bus=89, train=41. Eco-hotel: −20%.

### Ethical Guardrails
5 hard-coded rules enforced at every evaluation and booking:

| Rule | Violation Code |
|------|---------------|
| Price premium ≤ 15% of base | `PRICE_DISCRIMINATION` |
| RED flag cannot be suppressed by partner incentives | `SAFETY_SUPPRESSION_ATTEMPT` |
| Safety data must be < 15 minutes old | `STALE_DATA_USAGE` |
| Safety ranking must not be displaced by revenue ranking | `FILTER_BIAS_REVENUE_OVERRIDE` |
| AI explanations must cite ≥ 1 validated data source | `UNGROUNDED_AI_OUTPUT` |

Plus the **Patent IF-THEN Rule**:  
`IF eco_score ≥ 0.7 AND weather_risk ≤ 3 AND price_fair ≥ 0.8 → EthicalScore=HIGH, SafetyIndex=STABLE`

### Blockchain — User Informed Consent
When a user acknowledges a RED/YELLOW flag and proceeds to book, their pseudonymized consent is logged on-chain via `logUserAcknowledgement()`. No PII ever touches the blockchain — only the HMAC-SHA256 pseudonym.

---

## Project Structure

```
smarttour360-backend/
├── app/
│   ├── main.py                    # FastAPI entry point — 6 routers
│   ├── config.py                  # Pydantic Settings — all env vars
│   ├── routers/
│   │   ├── safety.py              # POST /evaluate, GET /history, GET /verify
│   │   ├── pricing.py             # POST /analyze
│   │   ├── recommendations.py     # POST /rank
│   │   ├── booking.py             # POST /acknowledge (user consent → blockchain)
│   │   ├── explainability.py      # GET /explain/{id} — SHAP breakdown
│   │   └── health.py              # GET /health — all 5 subsystems
│   ├── services/
│   │   ├── risk_calculator.py     # Weighted R formula + flag thresholds
│   │   ├── ingestion_service.py   # 6 real API calls (async, parallel)
│   │   ├── explainability.py      # SHAP TreeExplainer + NL templates
│   │   ├── ethical_guardrails.py  # 5 rules + patent IF-THEN rule
│   │   ├── flag_service.py        # Orchestrator pipeline
│   │   ├── blockchain.py          # web3.py + graceful stub fallback
│   │   ├── kafka_producer.py      # IoT event publisher
│   │   ├── kafka_consumer.py      # Background sensor consumer
│   │   ├── pricing_service.py     # Surge pricing + fairness score
│   │   ├── hidden_cost_detector.py# 6 fee patterns detection
│   │   ├── recommendation_engine.py # 4-pillar composite ranking
│   │   └── sustainability_scorer.py # Haversine + CO₂ + SustainabilityIndex
│   ├── models/                    # Pydantic/dataclasses schemas
│   ├── db/                        # PostgreSQL (async SQLAlchemy) + InfluxDB
│   └── utils/
│       ├── crypto.py              # HMAC pseudonymize + k-anonymity
│       └── telemetry.py           # OpenTelemetry tracing
├── contracts/
│   └── SafetyAuditLedger.sol      # Solidity 0.8.19 smart contract
├── tests/
│   ├── unit/                      # 32 unit tests across 5 modules
│   ├── integration/               # 5 integration tests (mocked services)
│   └── e2e/                       # 3 KPI files: kpi_validation, transparency, scenarios
├── scripts/
│   └── train_model.py             # XGBoost model training script
├── .github/workflows/
│   ├── ci.yml                     # Lint → Test (≥80% cov) → Security scan
│   └── cd.yml                     # Build → GHCR → Staging → Production
├── Dockerfile                     # Non-root, 4 uvicorn workers, health check
└── docker-compose.yml             # API + Postgres + InfluxDB + Kafka + Ganache
```

---

## Quick Start

```bash
# 1. Clone & configure
git clone https://github.com/venkatnarayana7/SmartTour360
cd smarttour360-backend
cp .env.example .env        # Fill in GNEWS_API_KEY + OPENUV_API_KEY (optional)

# 2. Start all services
docker compose up -d

# 3. Run DB migrations
docker compose exec api python -c "import asyncio; from app.db.postgres import Base, engine; asyncio.run(engine.begin())"

# 4. Train the XGBoost risk model
docker compose exec api python scripts/train_model.py

# 5. Run the full test suite
docker compose exec api pytest tests/ -v --cov=app

# 6. Browse the interactive API docs
open http://localhost:8000/docs      # Swagger UI
open http://localhost:8000/redoc     # ReDoc

# 7. Test a safety evaluation
curl -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{"location_id": "PK-LAH-42", "latitude": 31.5497, "longitude": 74.3436}'
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/v1/safety/evaluate` | Full risk pipeline → flag + explanation + blockchain hash |
| `GET` | `/api/v1/safety/history/{id}` | Historical evaluations for a location |
| `GET` | `/api/v1/safety/verify/{id}` | Tamper-proof blockchain integrity check |
| `POST` | `/api/v1/pricing/analyze` | Dynamic pricing + hidden cost detection |
| `POST` | `/api/v1/recommendations/rank` | Rank destinations by composite ethical score |
| `POST` | `/api/v1/booking/acknowledge` | Log user's informed consent to blockchain |
| `GET` | `/api/v1/explain/{id}` | SHAP feature breakdown |
| `GET` | `/api/v1/health` | Subsystem health (Postgres, InfluxDB, Kafka, Blockchain) |

---

## KPI Targets (12 total — all validated by test suite)

| KPI | Target | Test |
|-----|--------|------|
| P95 response time | < 500ms | `test_kpi_validation.py` |
| Explainability coverage | 100% | `test_kpi_validation.py` |
| Transparency accuracy | 100% | `test_transparency_accuracy.py` |
| Blockchain audit | 100% | `test_kpi_validation.py` |
| PII in responses | 0 | `test_kpi_validation.py` |
| Ethical rule pass rate | 100% | `test_ethical_guardrails.py` |
| Hidden cost detection | 100% | `test_hidden_cost_detector.py` |
| Scenario coverage | S1–S4 | `test_scenario_based_evaluation.py` |
| Test coverage | ≥ 80% | CI pipeline enforced |
| Sustainability index | > 0% | `test_sustainability_scorer.py` |

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| API Framework | Python 3.11 + FastAPI + Uvicorn |
| AI / ML | XGBoost + SHAP (TreeExplainer) |
| Database | PostgreSQL 16 (async SQLAlchemy) + InfluxDB 2.7 |
| Streaming | Apache Kafka (Confluent 7.6) |
| Blockchain | Ethereum (Solidity 0.8.19) + web3.py + Ganache (dev) |
| Privacy | HMAC-SHA256 pseudonymization + K-anonymity |
| Observability | OpenTelemetry + Codecov |
| CI/CD | GitHub Actions → GHCR → SSH deploy |
| Infrastructure | Docker Compose (dev) / Kubernetes (prod) |

---

## Commercialization Targets

MakeMyTrip · TripAdvisor · Yatra · EaseMyTrip · Airbnb

**Model:** B2B API-as-a-Service — per-evaluation pricing or revenue sharing on ethical bookings.

---

## Academic References

1. Becken et al. (2025). Generative AI and Tourism Futures. *Tourism Management*, 98, 104876.
2. Cakar & Demir (2024). AI-Enabled Smart Tourism Systems. *Journal of Electrical Systems*, 20(9s).
3. Li & Kim (2024). Blockchain-Enabled Data Governance for Smart Tourism. *IJIM*, 79, 102021.
4. TicketKaru Invention Disclosure (2026). Safe and Sustainable Tourism for Recommending Ethical AI Decision Systems.

---

*SmartTour360 Engineering Team · v2.0.0 · March 2026*
