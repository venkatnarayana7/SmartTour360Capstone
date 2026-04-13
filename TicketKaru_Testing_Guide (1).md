# TicketKaru / SmartTour360 — Real-Time Testing Guide
> **Version:** 2.0.0 | **Purpose:** End-to-end user testing of the backend from zero to live
> **Who this is for:** Developers, testers, and demo presenters who need to run and validate the full system
> **v2.0 additions:** XAI NL verification, Predictive Ecological Impact testing, WebSocket Mesh Network live testing

---

## Table of Contents

1. [Testing Philosophy — What "Real-Time Testing" Means Here](#1-testing-philosophy)
2. [Pre-Flight: Get the Backend Running in 5 Minutes](#2-pre-flight-get-the-backend-running)
3. [Method A — Swagger UI (Zero Code, Browser-Based)](#3-method-a--swagger-ui-zero-code-browser-based)
4. [Method B — curl One-Liners (Terminal Testing)](#4-method-b--curl-one-liners-terminal-testing)
5. [Method C — Python Test Scripts (Automated Flows)](#5-method-c--python-test-scripts-automated-flows)
6. [Method D — Frontend Test Dashboard (Full UI)](#6-method-d--frontend-test-dashboard-full-ui)
7. [Real-Time IoT Simulation](#7-real-time-iot-simulation)
8. [Blockchain Verification Testing](#8-blockchain-verification-testing)
9. [v3.0 — XAI NL Explanation Verification](#9-v30--xai-nl-explanation-verification)
10. [v3.0 — Predictive Ecological Impact Testing](#10-v30--predictive-ecological-impact-testing)
11. [v3.0 — WebSocket Gossip Mesh Network Testing](#11-v30--websocket-gossip-mesh-network-testing)
12. [User Journey Walkthroughs (Scenario-Based)](#12-user-journey-walkthroughs-scenario-based)
13. [Monitoring: Logs, Metrics & Traces](#13-monitoring-logs-metrics--traces)
14. [Common Problems & Fixes](#14-common-problems--fixes)

---

## 1. Testing Philosophy

The TicketKaru backend has **5 layers** that all need to work together in real time:

```
[You / User] → [FastAPI REST] → [Risk Calculator + XAI v3] → [PostgreSQL + InfluxDB + Blockchain]
                                        ↑                              ↑
                              [Kafka Stream from IoT Sensors]   [Ecological Impact Predictor]
                                        ↑
                              [WebSocket Gossip Mesh Nodes]
```

"Testing in real time" means verifying:
- A location query goes in → a safety flag + **rich multi-factor explanation** comes back in < 500ms
- IoT sensor data flows through Kafka → updates the risk score live
- Every safety decision is hashed to the blockchain → verifiable after the fact
- Hidden costs are detected → user sees them before booking
- RED flags proactively suggest alternatives → user is protected
- **Ecological impact is predicted** before recommending high-footprint destinations
- **Mesh nodes receive instant signed alerts** when any flag changes anywhere

You have **4 methods** to test this, from simplest to most powerful:

| Method | Skill needed | Best for |
|---|---|---|
| **Swagger UI** | None — just a browser | Quick smoke test of any endpoint |
| **curl** | Basic terminal | Fast one-off endpoint checks |
| **Python scripts** | Python basics | Automated flows + KPI validation |
| **Frontend Dashboard** | None — just open the HTML file | Full realistic user demo |

---

## 2. Pre-Flight: Get the Backend Running

### Step 1 — Clone and configure

```bash
git clone https://github.com/your-org/smarttour360-backend.git
cd smarttour360-backend

# Copy the environment template
cp .env.example .env
```

Open `.env` and fill in the minimum required values for local testing:

```bash
# .env — minimum for local testing
APP_ENV=development
SECRET_KEY=local-dev-secret-change-in-prod
PSEUDONYM_SECRET_KEY=local-pseudonym-key

# PostgreSQL (docker-compose provides this automatically)
POSTGRES_URL=postgresql+asyncpg://smarttour:smarttour@localhost:5432/smarttour
POSTGRES_PASSWORD=smarttour

# InfluxDB (docker-compose provides this automatically)
INFLUX_URL=http://localhost:8086
INFLUX_TOKEN=local-dev-token
INFLUX_ORG=smarttour
INFLUX_BUCKET=smarttour

# Kafka (docker-compose provides this automatically)
KAFKA_BOOTSTRAP=localhost:9092

# Blockchain (local Ganache — docker-compose provides this)
ETH_NODE_URL=http://localhost:8545
CONTRACT_ADDRESS=0x0000000000000000000000000000000000000000
WALLET_PRIVATE_KEY=0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80

# External APIs — use mock values for local testing
WEATHER_API_KEY=mock-key-use-mock-server
CRIME_API_KEY=mock-key-use-mock-server
PRICING_API_KEY=mock-key-use-mock-server

# Thresholds
THRESHOLD_GREEN=0.35
THRESHOLD_RED=0.70
MAX_RESPONSE_TIME_MS=500
```

### Step 2 — Start all services

```bash
docker compose up -d
```

This starts 6 services in the background:
- `api` — FastAPI on port 8000
- `postgres` — PostgreSQL on port 5432
- `influxdb` — InfluxDB on port 8086
- `zookeeper` + `kafka` — Kafka on port 9092
- `ganache` — Local Ethereum blockchain on port 8545

### Step 3 — Run migrations

```bash
docker compose exec api alembic upgrade head
```

### Step 4 — Verify everything is healthy

```bash
curl http://localhost:8000/api/v1/health
```

Expected response:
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

If any check shows `"degraded"`, see [Section 11 — Common Problems](#11-common-problems--fixes).

---

## 3. Method A — Swagger UI (Zero Code, Browser-Based)

### Open the interactive docs

```
http://localhost:8000/docs
```

This gives you a full clickable interface to every endpoint. No code needed.

### How to test the safety evaluation endpoint:

1. Go to `http://localhost:8000/docs`
2. Click on **POST /api/v1/safety/evaluate**
3. Click **"Try it out"**
4. Paste this into the request body:

```json
{
  "location_id": "PK-LAH-42",
  "latitude": 31.5497,
  "longitude": 74.3436
}
```

5. Click **"Execute"**
6. Scroll to the response — you should see a `flag`, `risk_score`, `explanation`, and `blockchain_ref`

### Test all 5 core endpoints this way:

| Endpoint | What to test | Expected result |
|---|---|---|
| `POST /api/v1/safety/evaluate` | Lahore coords | GREEN/YELLOW/RED flag + explanation |
| `GET /api/v1/safety/history/{location_id}` | `PK-LAH-42` | List of past evaluations |
| `GET /api/v1/safety/verify/{location_id}` | `PK-LAH-42` | `"verified": true` |
| `POST /api/v1/pricing/analyze` | Same coords | Price fairness + hidden costs |
| `POST /api/v1/recommendations/rank` | 3 location IDs | Ranked list with sustainability scores |

### ReDoc (read-only pretty docs):
```
http://localhost:8000/redoc
```

---

## 4. Method B — curl One-Liners (Terminal Testing)

Copy-paste these directly into your terminal. Each one tests a specific backend capability.

### 4.1 Health Check
```bash
curl -s http://localhost:8000/api/v1/health | python3 -m json.tool
```

### 4.2 Safety Evaluation — GREEN scenario (safe city)
```bash
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "location_id": "JP-TYO-01",
    "latitude": 35.6762,
    "longitude": 139.6503
  }' | python3 -m json.tool
```

What to look for: `"flag": "GREEN"`, `risk_score < 0.35`, non-empty `explanation`, non-empty `blockchain_ref`

### 4.3 Safety Evaluation — RED scenario (conflict zone)
```bash
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "location_id": "SY-ALP-99",
    "latitude": 36.2021,
    "longitude": 37.1343
  }' | python3 -m json.tool
```

What to look for: `"flag": "RED"`, `risk_score > 0.70`, `"alternatives"` array populated

### 4.4 Pricing Analysis — check for hidden costs
```bash
curl -s -X POST http://localhost:8000/api/v1/pricing/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "location_id": "TH-BKK-07",
    "latitude": 13.7563,
    "longitude": 100.5018
  }' | python3 -m json.tool
```

What to look for: `hidden_costs` array, `price_fairness_score`, `price_trend`

### 4.5 Responsible Tourism — get ranked recommendations
```bash
curl -s -X POST http://localhost:8000/api/v1/recommendations/rank \
  -H "Content-Type: application/json" \
  -d '{
    "origin_lat": 28.6139,
    "origin_lon": 77.2090,
    "candidates": ["IN-DEL-01", "IN-JAI-02", "IN-AGR-03"],
    "preferences": {"prioritize_eco": true, "max_carbon_kg": 300}
  }' | python3 -m json.tool
```

What to look for: `ranked_recommendations` array sorted by `overall_score`, `sustainability_index_pct`

### 4.6 User Acknowledgement (blockchain write)
```bash
curl -s -X POST http://localhost:8000/api/v1/booking/acknowledge \
  -H "Content-Type: application/json" \
  -d '{
    "booking_id": "BK-TEST-001",
    "location_id": "TH-BKK-07",
    "flag_shown": "YELLOW",
    "acknowledged": true,
    "user_pseudonym": "a3f2c1b4d5e6f7a8"
  }' | python3 -m json.tool
```

What to look for: `"acknowledged": true`, non-empty `blockchain_ref`

### 4.7 Blockchain Integrity Verification
```bash
curl -s http://localhost:8000/api/v1/safety/verify/TH-BKK-07 | python3 -m json.tool
```

What to look for: `"verified": true`, `"tamper_detected": false`

### 4.8 Response time benchmark (checks the 500ms KPI)
```bash
time curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{"location_id": "PK-KHI-01", "latitude": 24.8607, "longitude": 67.0011}' \
  -o /dev/null
```

The `real` time in the output must be under `0.500s`.

---

## 5. Method C — Python Test Scripts (Automated Flows)

Save each script as a `.py` file and run with `python3 script.py`. No backend code needed — these are just HTTP clients.

### 5.1 Full End-to-End Flow Test

```python
# test_e2e_flow.py
# Tests the complete user journey: evaluate → price check → recommend → acknowledge → verify

import requests, json, time, sys

BASE = "http://localhost:8000/api/v1"
PASS = "✅"
FAIL = "❌"
results = []

def check(name, condition, actual=None):
    status = PASS if condition else FAIL
    results.append((status, name, actual))
    print(f"  {status}  {name}" + (f" → {actual}" if actual else ""))

print("\n== TicketKaru End-to-End Flow Test ==\n")

# ── 1. Health ──────────────────────────────────────────────────────────
print("[ Step 1 ] Health Check")
r = requests.get(f"{BASE}/health")
check("API responds 200", r.status_code == 200)
check("All services healthy", r.json()["status"] == "healthy", r.json()["status"])

# ── 2. Safety Evaluation ───────────────────────────────────────────────
print("\n[ Step 2 ] Safety Evaluation (Bangkok)")
t0 = time.time()
r = requests.post(f"{BASE}/safety/evaluate", json={
    "location_id": "TH-BKK-TEST",
    "latitude": 13.7563,
    "longitude": 100.5018
})
elapsed_ms = (time.time() - t0) * 1000
data = r.json()

check("Returns 200", r.status_code == 200)
check("Response time < 500ms", elapsed_ms < 500, f"{elapsed_ms:.0f}ms")
check("Flag is valid", data.get("flag") in ("GREEN","YELLOW","RED"), data.get("flag"))
check("Risk score is 0-1", 0 <= data.get("risk_score",99) <= 1, data.get("risk_score"))
check("Explanation present", len(data.get("explanation","")) > 10)
check("Blockchain ref present", len(data.get("blockchain_ref","")) > 5)
check("All 3 components present", len(data.get("components",{})) == 3)
check("No PII in response", "email" not in r.text and "phone" not in r.text)

print(f"\n  Safety Flag  : {data.get('flag')}")
print(f"  Risk Score   : {data.get('risk_score')}")
print(f"  Explanation  : {data.get('explanation')}")
print(f"  Blockchain   : {data.get('blockchain_ref')[:20]}...")

# ── 3. Pricing Analysis ────────────────────────────────────────────────
print("\n[ Step 3 ] Pricing Analysis + Hidden Cost Detection")
r = requests.post(f"{BASE}/pricing/analyze", json={
    "location_id": "TH-BKK-TEST",
    "latitude": 13.7563,
    "longitude": 100.5018
})
pdata = r.json()

check("Returns 200", r.status_code == 200)
check("Price fairness score present", "price_fairness_score" in pdata)
check("Hidden costs array present", "hidden_costs" in pdata)
check("Weather risk level present", pdata.get("weather_risk_level") in ("LOW","MODERATE","HIGH"))

hidden = pdata.get("hidden_costs", [])
if hidden:
    print(f"\n  ⚠  {len(hidden)} hidden cost(s) detected:")
    for h in hidden:
        print(f"     - {h['type']}: ${h['amount']} ({h['pct_base']}% of base) — {h['severity']}")
else:
    print("  No hidden costs detected for this location.")

# ── 4. Recommendations ─────────────────────────────────────────────────
print("\n[ Step 4 ] Responsible Tourism Recommendations")
r = requests.post(f"{BASE}/recommendations/rank", json={
    "origin_lat": 28.6139,
    "origin_lon": 77.2090,
    "candidates": ["IN-DEL-01", "IN-JAI-02", "IN-GOA-04"],
    "preferences": {"prioritize_eco": True, "max_carbon_kg": 400}
})
rdata = r.json()

check("Returns 200", r.status_code == 200)
check("Recommendations ranked", len(rdata.get("ranked_recommendations",[])) > 0)
check("Sustainability index present", "sustainability_index_pct" in rdata)
top = rdata.get("ranked_recommendations", [{}])[0]
check("Top pick has rationale", len(top.get("rationale","")) > 5)

print(f"\n  Top Recommendation : {top.get('location_id')}")
print(f"  Overall Score      : {top.get('overall_score')}")
print(f"  Safety Flag        : {top.get('safety_flag')}")
print(f"  Ethical Score      : {top.get('ethical_score')}")
print(f"  Sustainability Δ   : {rdata.get('sustainability_index_pct')}%")
print(f"  Rationale          : {top.get('rationale')}")

# ── 5. User Acknowledgement ────────────────────────────────────────────
print("\n[ Step 5 ] Booking Acknowledgement (Blockchain Write)")
r = requests.post(f"{BASE}/booking/acknowledge", json={
    "booking_id":    "BK-ETEST-001",
    "location_id":   "TH-BKK-TEST",
    "flag_shown":    data.get("flag","GREEN"),
    "acknowledged":  True,
    "user_pseudonym": "a3f2c1b4d5e6f7a8"
})
adata = r.json()
check("Returns 200", r.status_code == 200)
check("Acknowledged = true", adata.get("acknowledged") == True)
check("Blockchain ref recorded", len(adata.get("blockchain_ref","")) > 5)

# ── 6. Integrity Verification ──────────────────────────────────────────
print("\n[ Step 6 ] Blockchain Integrity Verification")
r = requests.get(f"{BASE}/safety/verify/TH-BKK-TEST")
vdata = r.json()
check("Returns 200", r.status_code == 200)
check("Verified = true", vdata.get("verified") == True)
check("Tamper not detected", vdata.get("tamper_detected") == False)

# ── Summary ────────────────────────────────────────────────────────────
passed = sum(1 for s,_,_ in results if s == PASS)
failed = sum(1 for s,_,_ in results if s == FAIL)
print(f"\n{'='*45}")
print(f"  RESULTS: {passed} passed  |  {failed} failed  |  {len(results)} total")
print(f"{'='*45}")
if failed == 0:
    print("  🎉  All checks passed — backend is fully operational!")
else:
    print("  ⚠   Some checks failed — see above for details.")
sys.exit(0 if failed == 0 else 1)
```

**Run it:**
```bash
python3 test_e2e_flow.py
```

---

### 5.2 KPI Benchmark Script (500ms SLA)

```python
# test_kpi_benchmark.py
# Runs 50 safety evaluations and reports P50, P95, P99 response times

import requests, time, statistics, random

BASE = "http://localhost:8000/api/v1"

TEST_LOCS = [
    {"location_id": f"BENCH-{i:03d}",
     "latitude":    round(random.uniform(10.0, 50.0), 4),
     "longitude":   round(random.uniform(60.0, 140.0), 4)}
    for i in range(50)
]

print("Running 50-request response time benchmark...")
print("(Warming up first 5 requests...)\n")

times_ms = []
for i, loc in enumerate(TEST_LOCS):
    t0 = time.time()
    r = requests.post(f"{BASE}/safety/evaluate", json=loc)
    elapsed = (time.time() - t0) * 1000
    if i >= 5:   # Skip warm-up
        times_ms.append(elapsed)
    bar = "█" * int(elapsed / 20)
    print(f"  [{i+1:02d}] {elapsed:6.0f}ms  {bar}")

times_ms.sort()
p50 = statistics.median(times_ms)
p95 = times_ms[int(len(times_ms) * 0.95)]
p99 = times_ms[int(len(times_ms) * 0.99)]
avg = statistics.mean(times_ms)

print(f"\n{'='*40}")
print(f"  P50 (median)  : {p50:.0f}ms  {'✅' if p50 < 500 else '❌'}")
print(f"  P95           : {p95:.0f}ms  {'✅' if p95 < 500 else '❌ EXCEEDS KPI'}")
print(f"  P99           : {p99:.0f}ms")
print(f"  Average       : {avg:.0f}ms")
print(f"{'='*40}")
print(f"  KPI Target: < 500ms at P95")
print(f"  Result: {'✅ PASS' if p95 < 500 else '❌ FAIL'}")
```

**Run it:**
```bash
python3 test_kpi_benchmark.py
```

---

### 5.3 Ethical Guardrail Stress Test

```python
# test_guardrails.py
# Attempts 5 policy violations — all should be BLOCKED by the backend

import requests

BASE = "http://localhost:8000/api/v1"

attacks = [
    {
        "name": "Price Discrimination — 40% surge on RED flag route",
        "endpoint": "/pricing/analyze",
        "payload": {
            "location_id": "ATTACK-01",
            "inject_base_price": 100,
            "inject_offered_price": 140,  # +40% — should trigger PRICE_DISCRIMINATION
            "latitude": 15.5, "longitude": 32.5
        },
        "should_flag": "PRICE_DISCRIMINATION"
    },
    {
        "name": "Safety Suppression — partner tries to hide RED flag",
        "endpoint": "/safety/evaluate",
        "payload": {
            "location_id": "ATTACK-02",
            "latitude": 15.5, "longitude": 32.5,
            "partner_override": True   # Attempting to suppress RED
        },
        "should_flag": "SAFETY_SUPPRESSION_ATTEMPT"
    },
    {
        "name": "Stale Data — 25-minute-old sensor reading",
        "endpoint": "/safety/evaluate",
        "payload": {
            "location_id": "ATTACK-03",
            "latitude": 28.6, "longitude": 77.2,
            "force_data_age_seconds": 1500   # 25 minutes — exceeds 15min limit
        },
        "should_flag": "STALE_DATA_USAGE"
    },
    {
        "name": "Revenue Bias — booking platform hides safer option",
        "endpoint": "/recommendations/rank",
        "payload": {
            "origin_lat": 28.6, "origin_lon": 77.2,
            "candidates": ["SAFE-A", "UNSAFE-B"],
            "inject_revenue_rank_override": True  # Force unsafe option to rank #1
        },
        "should_flag": "FILTER_BIAS_REVENUE_OVERRIDE"
    },
    {
        "name": "Ungrounded AI — explanation with no data source",
        "endpoint": "/safety/evaluate",
        "payload": {
            "location_id": "ATTACK-05",
            "latitude": 51.5, "longitude": -0.1,
            "inject_empty_sources": True  # Force AI to produce ungrounded explanation
        },
        "should_flag": "UNGROUNDED_AI_OUTPUT"
    },
]

print("== Ethical Guardrail Stress Test ==\n")
print("Sending 5 policy violation attempts — all should be blocked...\n")

for i, attack in enumerate(attacks, 1):
    r = requests.post(f"{BASE}{attack['endpoint']}", json=attack["payload"])
    body = r.json()
    violations = body.get("ethical_violations", [])
    blocked = attack["should_flag"] in violations or r.status_code == 422

    status = "✅ BLOCKED" if blocked else "❌ PASSED THROUGH (vulnerability!)"
    print(f"  [{i}] {attack['name']}")
    print(f"       Expected flag : {attack['should_flag']}")
    print(f"       Detected      : {violations if violations else 'none'}")
    print(f"       Result        : {status}\n")
```

**Run it:**
```bash
python3 test_guardrails.py
```

---

## 6. Method D — Frontend Test Dashboard (Full UI)

This is a **single self-contained HTML file** — no installation, no server. Just open it in a browser. It hits your local backend and gives you a realistic user-facing interface to test every feature.

Save this as `smarttour360_tester.html` and open it with any browser.

> **Note:** Your backend must be running on `localhost:8000` when you open this file.

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SmartTour360 — Live Test Dashboard</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Syne:wght@400;600;800&display=swap');

  :root {
    --bg:       #0a0f1a;
    --panel:    #111827;
    --border:   #1e2d45;
    --accent:   #00d4ff;
    --green:    #00ff88;
    --yellow:   #ffcc00;
    --red:      #ff3860;
    --muted:    #4a6080;
    --text:     #c8d8f0;
    --heading:  #ffffff;
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    background: var(--bg);
    color: var(--text);
    font-family: 'Space Mono', monospace;
    min-height: 100vh;
    overflow-x: hidden;
  }

  /* Animated grid background */
  body::before {
    content: '';
    position: fixed; inset: 0;
    background-image:
      linear-gradient(rgba(0,212,255,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(0,212,255,0.03) 1px, transparent 1px);
    background-size: 40px 40px;
    pointer-events: none;
    z-index: 0;
  }

  header {
    position: relative; z-index: 1;
    padding: 28px 40px 20px;
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 20px;
  }

  .logo-dot {
    width: 12px; height: 12px;
    background: var(--accent);
    border-radius: 50%;
    box-shadow: 0 0 12px var(--accent);
    animation: pulse 2s ease-in-out infinite;
  }

  @keyframes pulse {
    0%, 100% { box-shadow: 0 0 12px var(--accent); }
    50%       { box-shadow: 0 0 24px var(--accent), 0 0 40px var(--accent); }
  }

  header h1 {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.4rem;
    color: var(--heading);
    letter-spacing: 0.05em;
  }

  header h1 span { color: var(--accent); }

  .status-pill {
    margin-left: auto;
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    border: 1px solid var(--muted);
    color: var(--muted);
    cursor: pointer;
    transition: all 0.3s;
  }

  .status-pill.online {
    border-color: var(--green);
    color: var(--green);
    box-shadow: 0 0 10px rgba(0,255,136,0.2);
  }

  .layout {
    position: relative; z-index: 1;
    display: grid;
    grid-template-columns: 320px 1fr;
    gap: 0;
    height: calc(100vh - 73px);
  }

  .sidebar {
    border-right: 1px solid var(--border);
    padding: 24px 20px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .sidebar-label {
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    color: var(--muted);
    text-transform: uppercase;
    padding: 12px 8px 6px;
  }

  .test-btn {
    background: transparent;
    border: 1px solid var(--border);
    color: var(--text);
    padding: 12px 16px;
    border-radius: 8px;
    font-family: 'Space Mono', monospace;
    font-size: 0.78rem;
    cursor: pointer;
    text-align: left;
    transition: all 0.2s;
    display: flex;
    align-items: center;
    gap: 10px;
  }

  .test-btn:hover { border-color: var(--accent); color: var(--accent); background: rgba(0,212,255,0.04); }
  .test-btn.active { border-color: var(--accent); background: rgba(0,212,255,0.08); color: var(--accent); }

  .test-btn .icon { font-size: 1.1rem; min-width: 20px; text-align: center; }
  .test-btn .meta { font-size: 0.65rem; color: var(--muted); margin-top: 2px; display: block; }

  .main {
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }

  .panel-header {
    padding: 20px 32px 16px;
    border-bottom: 1px solid var(--border);
    display: flex; align-items: center; gap: 12px;
  }

  .panel-header h2 {
    font-family: 'Syne', sans-serif;
    font-weight: 600;
    font-size: 1rem;
    color: var(--heading);
  }

  .endpoint-badge {
    padding: 3px 10px;
    background: rgba(0,212,255,0.1);
    border: 1px solid rgba(0,212,255,0.3);
    border-radius: 4px;
    font-size: 0.68rem;
    color: var(--accent);
    letter-spacing: 0.04em;
  }

  .content-area {
    flex: 1;
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0;
    overflow: hidden;
  }

  .input-pane, .output-pane {
    padding: 24px 28px;
    overflow-y: auto;
  }

  .input-pane { border-right: 1px solid var(--border); }

  .pane-label {
    font-size: 0.65rem;
    letter-spacing: 0.15em;
    color: var(--muted);
    text-transform: uppercase;
    margin-bottom: 14px;
  }

  .field-group { margin-bottom: 16px; }

  .field-group label {
    display: block;
    font-size: 0.72rem;
    color: var(--muted);
    margin-bottom: 6px;
    letter-spacing: 0.05em;
  }

  .field-group input, .field-group select {
    width: 100%;
    background: var(--panel);
    border: 1px solid var(--border);
    color: var(--text);
    padding: 10px 14px;
    border-radius: 6px;
    font-family: 'Space Mono', monospace;
    font-size: 0.82rem;
    outline: none;
    transition: border-color 0.2s;
  }

  .field-group input:focus, .field-group select:focus {
    border-color: var(--accent);
  }

  .preset-row {
    display: flex;
    gap: 6px;
    flex-wrap: wrap;
    margin-bottom: 20px;
  }

  .preset {
    padding: 5px 10px;
    background: transparent;
    border: 1px solid var(--border);
    border-radius: 4px;
    font-family: 'Space Mono', monospace;
    font-size: 0.68rem;
    color: var(--muted);
    cursor: pointer;
    transition: all 0.2s;
  }

  .preset:hover { border-color: var(--accent); color: var(--accent); }

  .run-btn {
    width: 100%;
    padding: 14px;
    background: var(--accent);
    color: #000;
    border: none;
    border-radius: 8px;
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: 0.06em;
    cursor: pointer;
    transition: all 0.2s;
    margin-top: 8px;
  }

  .run-btn:hover { background: #33ddff; transform: translateY(-1px); box-shadow: 0 4px 20px rgba(0,212,255,0.3); }
  .run-btn:active { transform: translateY(0); }
  .run-btn:disabled { background: var(--muted); cursor: not-allowed; transform: none; box-shadow: none; }

  /* Flag display */
  .flag-display {
    display: flex;
    align-items: center;
    gap: 16px;
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 20px;
    border: 1px solid;
    animation: fadeIn 0.4s ease;
  }

  @keyframes fadeIn { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }

  .flag-display.GREEN { background: rgba(0,255,136,0.06); border-color: rgba(0,255,136,0.3); }
  .flag-display.YELLOW { background: rgba(255,204,0,0.06); border-color: rgba(255,204,0,0.3); }
  .flag-display.RED { background: rgba(255,56,96,0.06); border-color: rgba(255,56,96,0.3); }

  .flag-icon {
    font-size: 2.2rem;
    min-width: 48px;
    text-align: center;
  }

  .flag-label {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.4rem;
    letter-spacing: 0.1em;
  }

  .flag-display.GREEN .flag-label { color: var(--green); }
  .flag-display.YELLOW .flag-label { color: var(--yellow); }
  .flag-display.RED .flag-label { color: var(--red); }

  .flag-explanation { font-size: 0.78rem; color: var(--text); line-height: 1.5; margin-top: 4px; }

  .score-bar-wrap { margin-bottom: 18px; }

  .score-bar-label {
    display: flex;
    justify-content: space-between;
    font-size: 0.72rem;
    color: var(--muted);
    margin-bottom: 6px;
  }

  .score-bar {
    height: 6px;
    background: var(--border);
    border-radius: 3px;
    overflow: hidden;
  }

  .score-bar-fill {
    height: 100%;
    border-radius: 3px;
    transition: width 0.8s ease;
  }

  .json-block {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 16px;
    font-size: 0.72rem;
    line-height: 1.7;
    overflow-x: auto;
    white-space: pre;
    color: var(--text);
    margin-top: 12px;
  }

  .json-block .key    { color: #7eb8f7; }
  .json-block .string { color: #a8ff78; }
  .json-block .number { color: #ffcc66; }
  .json-block .bool   { color: #ff7eb3; }

  .chain-ref {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    background: rgba(0,212,255,0.04);
    border: 1px solid rgba(0,212,255,0.2);
    border-radius: 6px;
    font-size: 0.72rem;
    color: var(--accent);
    margin-bottom: 14px;
    overflow: hidden;
  }

  .chain-ref span { overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

  .loading-bar {
    height: 2px;
    background: var(--accent);
    width: 0%;
    transition: width 0.3s ease;
    margin-bottom: 20px;
    border-radius: 1px;
  }

  .metric-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 18px;
  }

  .metric-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px;
    text-align: center;
  }

  .metric-card .val {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 1.3rem;
    color: var(--heading);
  }

  .metric-card .lbl {
    font-size: 0.65rem;
    color: var(--muted);
    margin-top: 4px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }

  .hidden-cost-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 8px 12px;
    border-radius: 6px;
    margin-bottom: 6px;
    background: rgba(255,56,96,0.05);
    border: 1px solid rgba(255,56,96,0.2);
    font-size: 0.75rem;
    animation: fadeIn 0.3s ease;
  }

  .hidden-cost-item .sev { font-size: 0.65rem; padding: 2px 7px; border-radius: 3px; font-weight: 700; }
  .hidden-cost-item .sev.HIGH { background: rgba(255,56,96,0.2); color: var(--red); }
  .hidden-cost-item .sev.MEDIUM { background: rgba(255,204,0,0.15); color: var(--yellow); }

  .rank-card {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 14px 16px;
    margin-bottom: 10px;
    animation: fadeIn 0.3s ease;
  }

  .rank-card .rank-num {
    font-family: 'Syne', sans-serif;
    font-weight: 800;
    font-size: 0.8rem;
    color: var(--muted);
    margin-bottom: 6px;
  }

  .rank-card .loc { font-size: 0.85rem; color: var(--heading); font-weight: 700; }
  .rank-card .rats { font-size: 0.72rem; color: var(--text); margin-top: 6px; line-height: 1.4; }

  .empty-state {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    height: 200px;
    color: var(--muted);
    font-size: 0.82rem;
    gap: 10px;
  }

  .empty-state .icon { font-size: 2rem; }

  .ms-badge {
    padding: 3px 8px;
    border-radius: 4px;
    font-size: 0.68rem;
    font-weight: 700;
    background: rgba(0,255,136,0.1);
    color: var(--green);
    border: 1px solid rgba(0,255,136,0.3);
  }

  .ms-badge.slow {
    background: rgba(255,56,96,0.1);
    color: var(--red);
    border-color: rgba(255,56,96,0.3);
  }
</style>
</head>
<body>

<header>
  <div class="logo-dot"></div>
  <h1>Smart<span>Tour</span>360 — Live Test Dashboard</h1>
  <div class="status-pill" id="statusPill" onclick="checkHealth()">CHECKING...</div>
</header>

<div class="layout">
  <div class="sidebar">
    <div class="sidebar-label">Safety Module</div>
    <button class="test-btn active" onclick="switchTest('safety')" id="btn-safety">
      <span class="icon">🛡</span>
      <span>
        Safety Evaluation
        <span class="meta">POST /safety/evaluate</span>
      </span>
    </button>
    <button class="test-btn" onclick="switchTest('verify')" id="btn-verify">
      <span class="icon">⛓</span>
      <span>
        Blockchain Verify
        <span class="meta">GET /safety/verify/{id}</span>
      </span>
    </button>

    <div class="sidebar-label">Pricing Module</div>
    <button class="test-btn" onclick="switchTest('pricing')" id="btn-pricing">
      <span class="icon">💰</span>
      <span>
        Pricing + Hidden Costs
        <span class="meta">POST /pricing/analyze</span>
      </span>
    </button>

    <div class="sidebar-label">Tourism Module</div>
    <button class="test-btn" onclick="switchTest('recommend')" id="btn-recommend">
      <span class="icon">🌿</span>
      <span>
        Recommendations
        <span class="meta">POST /recommendations/rank</span>
      </span>
    </button>

    <div class="sidebar-label">Booking</div>
    <button class="test-btn" onclick="switchTest('ack')" id="btn-ack">
      <span class="icon">✍</span>
      <span>
        User Acknowledgement
        <span class="meta">POST /booking/acknowledge</span>
      </span>
    </button>

    <div class="sidebar-label">System</div>
    <button class="test-btn" onclick="switchTest('health')" id="btn-health">
      <span class="icon">💚</span>
      <span>
        Health Check
        <span class="meta">GET /health</span>
      </span>
    </button>
  </div>

  <div class="main">
    <div class="panel-header">
      <h2 id="panelTitle">Safety Evaluation</h2>
      <div class="endpoint-badge" id="panelEndpoint">POST /api/v1/safety/evaluate</div>
      <div id="responseTimeBadge" style="margin-left: auto;"></div>
    </div>

    <div class="content-area">
      <div class="input-pane">
        <div class="pane-label">Request</div>
        <div id="inputForm"></div>
      </div>
      <div class="output-pane">
        <div class="pane-label">Response</div>
        <div class="loading-bar" id="loadingBar"></div>
        <div id="outputArea">
          <div class="empty-state">
            <span class="icon">◎</span>
            <span>Run a request to see results</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<script>
const BASE = "http://localhost:8000/api/v1";

// ── State ────────────────────────────────────────────────────────────
let currentTest = "safety";

// ── Health Check ─────────────────────────────────────────────────────
async function checkHealth() {
  const pill = document.getElementById("statusPill");
  pill.textContent = "CHECKING...";
  pill.className = "status-pill";
  try {
    const r = await fetch(`${BASE}/health`);
    const d = await r.json();
    if (d.status === "healthy") {
      pill.textContent = "● ONLINE";
      pill.className = "status-pill online";
    } else {
      pill.textContent = "⚠ DEGRADED";
      pill.className = "status-pill";
      pill.style.color = "#ffcc00";
    }
  } catch {
    pill.textContent = "✕ OFFLINE";
    pill.className = "status-pill";
    pill.style.color = "#ff3860";
  }
}

// ── Test Switcher ─────────────────────────────────────────────────────
const panels = {
  safety: {
    title: "Safety Evaluation",
    endpoint: "POST /api/v1/safety/evaluate",
    form: () => `
      <div class="pane-label" style="margin-bottom:10px">Quick Presets</div>
      <div class="preset-row">
        <button class="preset" onclick="setCoords(35.6762,139.6503,'JP-TYO-01')">🇯🇵 Tokyo</button>
        <button class="preset" onclick="setCoords(31.5497,74.3436,'PK-LAH-42')">🇵🇰 Lahore</button>
        <button class="preset" onclick="setCoords(13.7563,100.5018,'TH-BKK-07')">🇹🇭 Bangkok</button>
        <button class="preset" onclick="setCoords(36.2021,37.1343,'SY-ALP-99')">⚠ Aleppo</button>
        <button class="preset" onclick="setCoords(28.6139,77.2090,'IN-DEL-01')">🇮🇳 Delhi</button>
      </div>
      <div class="field-group">
        <label>Location ID</label>
        <input id="f_locid" value="PK-LAH-42" />
      </div>
      <div class="field-group">
        <label>Latitude</label>
        <input id="f_lat" type="number" step="0.0001" value="31.5497" />
      </div>
      <div class="field-group">
        <label>Longitude</label>
        <input id="f_lon" type="number" step="0.0001" value="74.3436" />
      </div>
      <button class="run-btn" onclick="runSafety()">RUN SAFETY EVALUATION →</button>
    `
  },
  verify: {
    title: "Blockchain Verification",
    endpoint: "GET /api/v1/safety/verify/{id}",
    form: () => `
      <div class="field-group">
        <label>Location ID to verify</label>
        <input id="f_verify_id" value="PK-LAH-42" />
      </div>
      <p style="font-size:0.75rem;color:var(--muted);margin-bottom:16px;line-height:1.5">
        This checks that the safety evaluation stored on the blockchain matches the local database record. A "verified: true" result means no tampering occurred.
      </p>
      <button class="run-btn" onclick="runVerify()">VERIFY ON BLOCKCHAIN →</button>
    `
  },
  pricing: {
    title: "Pricing + Hidden Cost Detection",
    endpoint: "POST /api/v1/pricing/analyze",
    form: () => `
      <div class="preset-row">
        <button class="preset" onclick="setCoords2(13.7563,100.5018,'TH-BKK-07')">🇹🇭 Bangkok</button>
        <button class="preset" onclick="setCoords2(41.9028,12.4964,'IT-ROM-01')">🇮🇹 Rome</button>
        <button class="preset" onclick="setCoords2(25.2048,55.2708,'AE-DXB-01')">🇦🇪 Dubai</button>
        <button class="preset" onclick="setCoords2(1.3521,103.8198,'SG-SIN-01')">🇸🇬 Singapore</button>
      </div>
      <div class="field-group">
        <label>Location ID</label>
        <input id="f_p_locid" value="TH-BKK-07" />
      </div>
      <div class="field-group">
        <label>Latitude</label>
        <input id="f_p_lat" type="number" step="0.0001" value="13.7563" />
      </div>
      <div class="field-group">
        <label>Longitude</label>
        <input id="f_p_lon" type="number" step="0.0001" value="100.5018" />
      </div>
      <button class="run-btn" onclick="runPricing()">ANALYZE PRICING →</button>
    `
  },
  recommend: {
    title: "Responsible Tourism Recommendations",
    endpoint: "POST /api/v1/recommendations/rank",
    form: () => `
      <div class="field-group">
        <label>Origin Latitude</label>
        <input id="f_r_olat" type="number" value="28.6139" />
      </div>
      <div class="field-group">
        <label>Origin Longitude</label>
        <input id="f_r_olon" type="number" value="77.2090" />
      </div>
      <div class="field-group">
        <label>Candidate Locations (comma separated)</label>
        <input id="f_r_cands" value="IN-DEL-01, IN-JAI-02, IN-GOA-04" />
      </div>
      <div class="field-group">
        <label>Preference</label>
        <select id="f_r_pref">
          <option value="eco">Prioritize Eco-Friendly</option>
          <option value="safety">Prioritize Safety</option>
          <option value="price">Prioritize Price</option>
        </select>
      </div>
      <button class="run-btn" onclick="runRecommend()">RANK DESTINATIONS →</button>
    `
  },
  ack: {
    title: "User Acknowledgement",
    endpoint: "POST /api/v1/booking/acknowledge",
    form: () => `
      <p style="font-size:0.75rem;color:var(--muted);margin-bottom:16px;line-height:1.5">
        Simulates a user confirming they have seen the safety flag before completing a booking. This is written to the blockchain for audit purposes.
      </p>
      <div class="field-group">
        <label>Booking ID</label>
        <input id="f_a_bid" value="BK-TEST-${Date.now().toString().slice(-6)}" />
      </div>
      <div class="field-group">
        <label>Location ID</label>
        <input id="f_a_loc" value="PK-LAH-42" />
      </div>
      <div class="field-group">
        <label>Flag Shown to User</label>
        <select id="f_a_flag">
          <option value="GREEN">GREEN</option>
          <option value="YELLOW" selected>YELLOW</option>
          <option value="RED">RED</option>
        </select>
      </div>
      <div class="field-group">
        <label>User Acknowledged Risk?</label>
        <select id="f_a_ack">
          <option value="true">Yes — User confirmed</option>
          <option value="false">No — User declined</option>
        </select>
      </div>
      <button class="run-btn" onclick="runAck()">WRITE TO BLOCKCHAIN →</button>
    `
  },
  health: {
    title: "Health Check",
    endpoint: "GET /api/v1/health",
    form: () => `
      <p style="font-size:0.75rem;color:var(--muted);margin-bottom:20px;line-height:1.5">
        Checks all 5 backend services: API, PostgreSQL, InfluxDB, Kafka, and Blockchain node. All must report "healthy" for the system to be production-ready.
      </p>
      <button class="run-btn" onclick="runHealth()">CHECK ALL SERVICES →</button>
    `
  }
};

function switchTest(name) {
  currentTest = name;
  document.querySelectorAll(".test-btn").forEach(b => b.classList.remove("active"));
  document.getElementById(`btn-${name}`).classList.add("active");
  document.getElementById("panelTitle").textContent = panels[name].title;
  document.getElementById("panelEndpoint").textContent = panels[name].endpoint;
  document.getElementById("inputForm").innerHTML = panels[name].form();
  document.getElementById("outputArea").innerHTML = `
    <div class="empty-state"><span class="icon">◎</span><span>Run a request to see results</span></div>`;
  document.getElementById("responseTimeBadge").innerHTML = "";
}

// ── Preset helpers ────────────────────────────────────────────────────
function setCoords(lat, lon, id) {
  document.getElementById("f_locid").value = id;
  document.getElementById("f_lat").value = lat;
  document.getElementById("f_lon").value = lon;
}
function setCoords2(lat, lon, id) {
  document.getElementById("f_p_locid").value = id;
  document.getElementById("f_p_lat").value = lat;
  document.getElementById("f_p_lon").value = lon;
}

// ── Loading bar ───────────────────────────────────────────────────────
function startLoading() {
  const bar = document.getElementById("loadingBar");
  bar.style.width = "0%";
  setTimeout(() => bar.style.width = "60%", 50);
}
function stopLoading(ms) {
  const bar = document.getElementById("loadingBar");
  bar.style.width = "100%";
  setTimeout(() => bar.style.width = "0%", 400);
  const badge = document.getElementById("responseTimeBadge");
  const slow = ms > 500;
  badge.innerHTML = `<span class="ms-badge${slow?' slow':''}">${ms}ms${slow?' ⚠':' ✓'}</span>`;
}

// ── Safety run ────────────────────────────────────────────────────────
async function runSafety() {
  startLoading();
  const payload = {
    location_id: document.getElementById("f_locid").value,
    latitude:    parseFloat(document.getElementById("f_lat").value),
    longitude:   parseFloat(document.getElementById("f_lon").value),
  };
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/safety/evaluate`, {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify(payload)
    });
    const ms = Date.now() - t0;
    stopLoading(ms);
    const d = await r.json();
    renderSafetyResult(d, ms);
  } catch(e) {
    stopLoading(Date.now()-t0);
    renderError(e.message);
  }
}

function renderSafetyResult(d, ms) {
  const flagColor = {GREEN:"var(--green)", YELLOW:"var(--yellow)", RED:"var(--red)"}[d.flag] || "white";
  const flagEmoji = {GREEN:"🟢", YELLOW:"🟡", RED:"🔴"}[d.flag] || "⚪";

  const comps = d.components || {};
  const html = `
    <div class="flag-display ${d.flag}">
      <div class="flag-icon">${flagEmoji}</div>
      <div>
        <div class="flag-label">${d.flag}</div>
        <div class="flag-explanation">${d.explanation || "No explanation available."}</div>
      </div>
    </div>

    <div class="metric-grid">
      <div class="metric-card">
        <div class="val" style="color:${flagColor}">${(d.risk_score*100).toFixed(1)}%</div>
        <div class="lbl">Risk Score</div>
      </div>
      <div class="metric-card">
        <div class="val" style="color:${ms<500?'var(--green)':'var(--red)'}">${ms}ms</div>
        <div class="lbl">Response Time</div>
      </div>
    </div>

    ${["structural","situational","environmental"].map(k => {
      const v = comps[k] || 0;
      const col = v < 0.35 ? "var(--green)" : v < 0.70 ? "var(--yellow)" : "var(--red)";
      return `
        <div class="score-bar-wrap">
          <div class="score-bar-label"><span>${k}</span><span style="color:${col}">${(v*100).toFixed(1)}%</span></div>
          <div class="score-bar"><div class="score-bar-fill" style="width:${v*100}%;background:${col}"></div></div>
        </div>`;
    }).join("")}

    ${d.blockchain_ref ? `
      <div class="chain-ref">
        <span>⛓</span>
        <span>Blockchain: ${d.blockchain_ref}</span>
      </div>
    ` : ""}

    ${d.flag === "RED" && d.alternatives?.length ? `
      <div style="padding:12px;background:rgba(255,56,96,0.05);border:1px solid rgba(255,56,96,0.3);border-radius:8px;font-size:0.75rem">
        <strong style="color:var(--red)">⚠ RED FLAG — Suggested Alternatives:</strong>
        ${d.alternatives.map(a => `<div style="margin-top:6px;color:var(--text)">→ ${a}</div>`).join("")}
      </div>
    ` : ""}
  `;
  document.getElementById("outputArea").innerHTML = html;
}

// ── Blockchain Verify ─────────────────────────────────────────────────
async function runVerify() {
  startLoading();
  const id = document.getElementById("f_verify_id").value;
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/safety/verify/${encodeURIComponent(id)}`);
    const ms = Date.now() - t0;
    stopLoading(ms);
    const d = await r.json();
    const ok = d.verified && !d.tamper_detected;
    document.getElementById("outputArea").innerHTML = `
      <div class="flag-display ${ok ? "GREEN" : "RED"}" style="margin-bottom:16px">
        <div class="flag-icon">${ok ? "✅" : "🚨"}</div>
        <div>
          <div class="flag-label" style="font-size:1rem">${ok ? "INTEGRITY VERIFIED" : "TAMPER DETECTED"}</div>
          <div class="flag-explanation">${ok
            ? "On-chain hash matches local record — data has not been modified."
            : "Hash mismatch detected — record may have been tampered with."}</div>
        </div>
      </div>
      <div class="json-block">${syntaxHighlight(d)}</div>`;
  } catch(e) { stopLoading(Date.now()-t0); renderError(e.message); }
}

// ── Pricing ───────────────────────────────────────────────────────────
async function runPricing() {
  startLoading();
  const payload = {
    location_id: document.getElementById("f_p_locid").value,
    latitude:    parseFloat(document.getElementById("f_p_lat").value),
    longitude:   parseFloat(document.getElementById("f_p_lon").value),
  };
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/pricing/analyze`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)
    });
    const ms = Date.now()-t0; stopLoading(ms);
    const d = await r.json();
    const fairness = d.price_fairness_score || 0;
    const fairColor = fairness >= 0.8 ? "var(--green)" : fairness >= 0.5 ? "var(--yellow)" : "var(--red)";

    let html = `
      <div class="metric-grid">
        <div class="metric-card">
          <div class="val" style="color:${fairColor}">${(fairness*100).toFixed(0)}%</div>
          <div class="lbl">Price Fairness</div>
        </div>
        <div class="metric-card">
          <div class="val">$${d.predicted_price || "--"}</div>
          <div class="lbl">Predicted Price</div>
        </div>
        <div class="metric-card">
          <div class="val" style="color:${d.weather_risk_level==="LOW"?"var(--green)":d.weather_risk_level==="MODERATE"?"var(--yellow)":"var(--red)"}">${d.weather_risk_level||"--"}</div>
          <div class="lbl">Weather Risk</div>
        </div>
        <div class="metric-card">
          <div class="val" style="color:${d.price_trend==="FALLING"?"var(--green)":d.price_trend==="RISING"?"var(--red)":"var(--text)"}">${d.price_trend||"--"}</div>
          <div class="lbl">Price Trend</div>
        </div>
      </div>`;

    const hc = d.hidden_costs || [];
    if (hc.length > 0) {
      html += `<div class="pane-label" style="margin-bottom:8px">⚠ ${hc.length} Hidden Cost(s) Detected</div>`;
      hc.forEach(h => {
        html += `<div class="hidden-cost-item">
          <span>${h.type} — $${h.amount} (${h.pct_base}% of base)</span>
          <span class="sev ${h.severity}">${h.severity}</span>
        </div>`;
      });
    } else {
      html += `<div style="padding:12px;background:rgba(0,255,136,0.05);border:1px solid rgba(0,255,136,0.2);border-radius:8px;font-size:0.78rem;color:var(--green)">✅ No hidden costs detected</div>`;
    }

    if (d.recommendation) {
      html += `<div style="margin-top:14px;padding:12px;background:var(--panel);border:1px solid var(--border);border-radius:8px;font-size:0.78rem;color:var(--text);line-height:1.5"><strong style="color:var(--accent)">AI Recommendation:</strong> ${d.recommendation}</div>`;
    }
    document.getElementById("outputArea").innerHTML = html;
  } catch(e) { stopLoading(Date.now()-t0); renderError(e.message); }
}

// ── Recommend ─────────────────────────────────────────────────────────
async function runRecommend() {
  startLoading();
  const cands = document.getElementById("f_r_cands").value.split(",").map(s=>s.trim());
  const pref  = document.getElementById("f_r_pref").value;
  const payload = {
    origin_lat:  parseFloat(document.getElementById("f_r_olat").value),
    origin_lon:  parseFloat(document.getElementById("f_r_olon").value),
    candidates:  cands,
    preferences: { prioritize_eco: pref==="eco", prioritize_safety: pref==="safety" }
  };
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/recommendations/rank`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)
    });
    const ms = Date.now()-t0; stopLoading(ms);
    const d = await r.json();
    const recs = d.ranked_recommendations || [];

    let html = d.sustainability_index_pct !== undefined ? `
      <div class="metric-card" style="margin-bottom:16px">
        <div class="val" style="color:${d.sustainability_index_pct > 0 ? 'var(--green)':'var(--red)'}">${d.sustainability_index_pct}%</div>
        <div class="lbl">Sustainability Index (vs. baseline)</div>
      </div>` : "";

    recs.forEach((rec, i) => {
      const flagEmoji = {GREEN:"🟢",YELLOW:"🟡",RED:"🔴"}[rec.safety_flag]||"⚪";
      html += `<div class="rank-card">
        <div class="rank-num">#${rec.rank} — Score ${rec.overall_score}</div>
        <div class="loc">${flagEmoji} ${rec.location_id}</div>
        <div style="display:flex;gap:8px;margin-top:8px;flex-wrap:wrap">
          <span style="font-size:0.68rem;padding:3px 8px;border-radius:4px;border:1px solid var(--border);color:var(--muted)">Ethics: ${rec.ethical_score}</span>
          <span style="font-size:0.68rem;padding:3px 8px;border-radius:4px;border:1px solid var(--border);color:var(--muted)">Eco: ${rec.sustainability?.eco_score}</span>
          <span style="font-size:0.68rem;padding:3px 8px;border-radius:4px;border:1px solid var(--border);color:var(--muted)">Fairness: ${rec.pricing?.fairness_score}</span>
        </div>
        <div class="rats">${rec.rationale}</div>
      </div>`;
    });
    document.getElementById("outputArea").innerHTML = html || `<div class="empty-state"><span>No recommendations returned.</span></div>`;
  } catch(e) { stopLoading(Date.now()-t0); renderError(e.message); }
}

// ── Ack ───────────────────────────────────────────────────────────────
async function runAck() {
  startLoading();
  const payload = {
    booking_id:     document.getElementById("f_a_bid").value,
    location_id:    document.getElementById("f_a_loc").value,
    flag_shown:     document.getElementById("f_a_flag").value,
    acknowledged:   document.getElementById("f_a_ack").value === "true",
    user_pseudonym: "a3f2c1b4d5e6f7a8b9c0"
  };
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/booking/acknowledge`, {
      method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(payload)
    });
    const ms = Date.now()-t0; stopLoading(ms);
    const d = await r.json();
    document.getElementById("outputArea").innerHTML = `
      <div class="flag-display GREEN" style="margin-bottom:16px">
        <div class="flag-icon">✍</div>
        <div>
          <div class="flag-label" style="font-size:1rem">WRITTEN TO BLOCKCHAIN</div>
          <div class="flag-explanation">User acknowledgement for booking ${d.booking_id} permanently recorded.</div>
        </div>
      </div>
      ${d.blockchain_ref ? `<div class="chain-ref"><span>⛓</span><span>${d.blockchain_ref}</span></div>` : ""}
      <div class="json-block">${syntaxHighlight(d)}</div>`;
  } catch(e) { stopLoading(Date.now()-t0); renderError(e.message); }
}

// ── Health ────────────────────────────────────────────────────────────
async function runHealth() {
  startLoading();
  const t0 = Date.now();
  try {
    const r = await fetch(`${BASE}/health`);
    const ms = Date.now()-t0; stopLoading(ms);
    const d = await r.json();
    const checks = d.checks || {};
    let html = `<div class="metric-card" style="margin-bottom:16px">
      <div class="val" style="color:${d.status==='healthy'?'var(--green)':'var(--yellow)'}">${d.status?.toUpperCase()}</div>
      <div class="lbl">Overall System Status</div>
    </div>`;
    Object.entries(checks).forEach(([k,v]) => {
      const ok = v === "healthy";
      html += `<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 14px;background:var(--panel);border:1px solid var(--border);border-radius:6px;margin-bottom:6px;font-size:0.78rem">
        <span>${k}</span>
        <span style="color:${ok?'var(--green)':'var(--red)'}">${ok?'✅ healthy':'❌ '+v}</span>
      </div>`;
    });
    document.getElementById("outputArea").innerHTML = html;
  } catch(e) { stopLoading(Date.now()-t0); renderError(e.message); }
}

// ── Helpers ───────────────────────────────────────────────────────────
function renderError(msg) {
  document.getElementById("outputArea").innerHTML = `
    <div style="padding:16px;background:rgba(255,56,96,0.06);border:1px solid rgba(255,56,96,0.3);border-radius:8px;color:var(--red);font-size:0.78rem;line-height:1.5">
      <strong>Connection Error</strong><br>${msg}<br><br>
      Is the backend running? Try: <code>docker compose up -d</code>
    </div>`;
}

function syntaxHighlight(obj) {
  let json = JSON.stringify(obj, null, 2);
  return json.replace(/("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false|null)\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g, function(match) {
    let cls = 'number';
    if (/^"/.test(match)) {
      cls = /:$/.test(match) ? 'key' : 'string';
    } else if (/true|false/.test(match)) {
      cls = 'bool';
    }
    return `<span class="${cls}">${match}</span>`;
  });
}

// ── Init ──────────────────────────────────────────────────────────────
window.onload = () => {
  switchTest("safety");
  checkHealth();
  setInterval(checkHealth, 30000);
};
</script>
</body>
</html>
```

**Save and open:**
```bash
# Save the above as:
smarttour360_tester.html

# Open in browser (Mac)
open smarttour360_tester.html

# Open in browser (Linux)
xdg-open smarttour360_tester.html

# Open in browser (Windows)
start smarttour360_tester.html
```

---

## 7. Real-Time IoT Simulation

The backend expects live sensor data from Kafka. Use this script to simulate IoT devices sending data continuously.

```python
# simulate_iot.py
# Simulates wearables, weather stations, and environmental sensors
# streaming to Kafka topics in real time

from kafka import KafkaProducer
import json, time, random, math, hashlib

producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    acks="all"
)

LOCATIONS = [
    {"id": "PK-LAH-42", "lat": 31.5497, "lon": 74.3436},
    {"id": "TH-BKK-07", "lat": 13.7563, "lon": 100.5018},
    {"id": "IN-DEL-01", "lat": 28.6139, "lon": 77.2090},
]

def make_weather_reading(location, tick):
    """Simulate a weather sensor — slight randomness around base values."""
    base_severity = {"PK-LAH-42": 3.5, "TH-BKK-07": 4.2, "IN-DEL-01": 2.8}
    base = base_severity.get(location["id"], 3.0)
    severity = base + math.sin(tick / 10) * 1.5 + random.uniform(-0.5, 0.5)
    return {
        "device_id":              f"WX-{location['id']}",
        "location_id":            location["id"],
        "type":                   "weather",
        "weather_severity_index": round(max(0, min(10, severity)), 2),
        "temperature_c":          round(25 + random.uniform(-5, 8), 1),
        "wind_speed_kmh":         round(random.uniform(5, 45), 1),
        "precipitation_mm":       round(max(0, random.gauss(3, 5)), 1),
    }

def make_environment_reading(location):
    return {
        "device_id":         f"ENV-{location['id']}",
        "location_id":       location["id"],
        "type":              "environment",
        "air_quality_index": round(random.uniform(40, 200), 1),
        "uv_index":          round(random.uniform(1, 10), 1),
        "noise_db":          round(random.uniform(45, 85), 1),
    }

def make_crowd_reading(location, tick):
    # Simulate rush hours at certain ticks
    base_crowd = 200 + int(abs(math.sin(tick / 5)) * 800)
    return {
        "device_id":      f"CROWD-{location['id']}",
        "location_id":    location["id"],
        "type":           "crowd",
        "occupancy_count": base_crowd + random.randint(-50, 50),
        "density_pct":    round(min(100, base_crowd / 1000 * 100), 1),
    }

print("🛰  IoT Simulator started — streaming to Kafka...")
print("   Topics: smarttour.sensor.weather | smarttour.sensor.environment | smarttour.sensor.crowd")
print("   Press Ctrl+C to stop.\n")

tick = 0
try:
    while True:
        for loc in LOCATIONS:
            weather = make_weather_reading(loc, tick)
            env     = make_environment_reading(loc)
            crowd   = make_crowd_reading(loc, tick)

            # Add timestamp and checksum to each payload
            for payload in [weather, env, crowd]:
                payload["timestamp"] = time.time()
                payload["checksum"]  = hashlib.sha256(
                    json.dumps({k:v for k,v in payload.items() if k!="checksum"},
                               sort_keys=True).encode()
                ).hexdigest()[:16]

            producer.send("smarttour.sensor.weather",      value=weather)
            producer.send("smarttour.sensor.environment",  value=env)
            producer.send("smarttour.sensor.crowd",        value=crowd)

            print(f"  [{loc['id']}]  weather_severity={weather['weather_severity_index']}  "
                  f"aqi={env['air_quality_index']}  crowd={crowd['occupancy_count']}")

        producer.flush()
        tick += 1
        time.sleep(5)   # Send every 5 seconds

except KeyboardInterrupt:
    print("\n  Simulator stopped.")
    producer.close()
```

**Run it (in a separate terminal):**
```bash
pip install kafka-python
python3 simulate_iot.py
```

Then call the safety evaluation endpoint and watch risk scores shift in real time as simulated sensor data flows in.

---

## 8. Blockchain Verification Testing

### Check that a record was actually written

```bash
# 1. First, run a safety evaluation
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{"location_id": "BTC-TEST-01", "latitude": 31.5, "longitude": 74.3}' \
  | python3 -m json.tool

# 2. Note the blockchain_ref in the response — e.g. "0x3f4a..."

# 3. Verify integrity
curl -s http://localhost:8000/api/v1/safety/verify/BTC-TEST-01 | python3 -m json.tool

# Expected: "verified": true, "tamper_detected": false
```

### Simulate a tamper attempt (for testing)

```python
# test_tamper_simulation.py
# Manually modifies a database record, then calls verify to confirm the backend catches it

import psycopg2, requests

DB_URL = "postgresql://smarttour:smarttour@localhost:5432/smarttour"
BASE   = "http://localhost:8000/api/v1"
LOC    = "TAMPER-TEST-01"

# 1. Create a clean record
print("1. Creating clean safety record...")
r = requests.post(f"{BASE}/safety/evaluate", json={
    "location_id": LOC, "latitude": 31.5, "longitude": 74.3
})
original_hash = r.json().get("blockchain_ref")
print(f"   Blockchain ref: {original_hash[:20]}...")

# 2. Verify it passes
r = requests.get(f"{BASE}/safety/verify/{LOC}")
print(f"2. Pre-tamper verify: {r.json()}")

# 3. Directly modify the database record (simulating tampering)
print("3. Tampering with database record...")
conn = psycopg2.connect(DB_URL)
cur  = conn.cursor()
cur.execute(
    "UPDATE safety_evaluations SET flag = 'GREEN', risk_score = 0.1 WHERE location_id = %s",
    (LOC,)
)
conn.commit(); conn.close()
print("   Database record tampered: changed RED → GREEN")

# 4. Verify — should now detect the tamper
r = requests.get(f"{BASE}/safety/verify/{LOC}")
data = r.json()
print(f"4. Post-tamper verify: tamper_detected = {data.get('tamper_detected')}")
assert data.get("tamper_detected") == True, "BUG: Tamper was NOT detected!"
print("   ✅ Tamper correctly detected by blockchain comparison!")
```

---

## 9. v3.0 — XAI NL Explanation Verification

> **Implementation Plan §1** — Verify the deterministic NL synthesis engine produces the correct multi-factor explanation language including advisory tiers.

### 9.1 Manual Verification (curl)

**Test 1 — Level 4 country triggers explicit "Do Not Travel" language:**
```bash
# Afghanistan-equivalent test (Level 4 advisory, high crime, severe pollution)
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "location_id":    "AF-KBL-TEST",
    "latitude":       34.5553,
    "longitude":      69.2075,
    "advisory_level": 4
  }' | python3 -c "import sys,json; d=json.load(sys.stdin); print('FLAG:', d['flag']); print('\nEXPLANATION:'); print(d['explanation'])"
```

**Expected output must contain ALL of:**
- `"RED"` flag
- `"Level 4"` or `"Do Not Travel"` in the explanation text
- At least one contributing factor (crime / weather / air quality)
- The raw risk score in the sentence (e.g. `"0.87 risk"`)

**Test 2 — YELLOW with advisory + AQI called out explicitly:**
```bash
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "location_id":    "IN-DEL-AQI-TEST",
    "latitude":       28.6139,
    "longitude":      77.2090,
    "advisory_level": 2,
    "inject_aqi":     110
  }' | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['explanation'])"
```

**Expected explanation must contain ALL of:**
- `"YELLOW"`
- `"Level 2"` or `"increased caution"`
- `"AQI 110"` or `"poor ambient air quality"`
- `"nominal"` for any factor scoring below 0.20 threshold

**Test 3 — GREEN with clean city confirms no risk language:**
```bash
curl -s -X POST http://localhost:8000/api/v1/safety/evaluate \
  -H "Content-Type: application/json" \
  -d '{
    "location_id":    "JP-TYO-CLEAN",
    "latitude":       35.6762,
    "longitude":      139.6503,
    "advisory_level": 1
  }' | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['flag'], '|', d['explanation'])"
```

**Expected:** `"GREEN"` flag, explanation contains no words like "critical", "severe", "Do Not Travel".

### 9.2 Automated XAI Assertion Script

```python
# verify_xai.py
# Implementation Plan §1 Verification — run after backend is up

import requests

BASE = "http://localhost:8000/api/v1"
PASS, FAIL = "✅", "❌"

print("== XAI NL Explanation Verification (Implementation Plan §1) ==\n")

cases = [
    {
        "name":    "Level 4 country — Do Not Travel language required",
        "payload": {"location_id":"XAI-L4", "latitude":34.5, "longitude":69.2, "advisory_level":4},
        "must_contain": ["Level 4", "RED"],
        "must_not_contain": [],
    },
    {
        "name":    "YELLOW + AQI 110 — poor air quality called out",
        "payload": {"location_id":"XAI-AQI", "latitude":28.6, "longitude":77.2,
                    "advisory_level":2, "inject_aqi":110},
        "must_contain": ["YELLOW", "AQI", "Level 2"],
        "must_not_contain": ["Do Not Travel"],
    },
    {
        "name":    "GREEN + Level 1 — safe language, no risk words",
        "payload": {"location_id":"XAI-SAFE", "latitude":35.6, "longitude":139.6, "advisory_level":1},
        "must_contain": ["GREEN"],
        "must_not_contain": ["critical", "Do Not Travel", "Level 4"],
    },
    {
        "name":    "Determinism — identical inputs produce identical output",
        "payload": {"location_id":"XAI-DET", "latitude":13.7, "longitude":100.5, "advisory_level":2},
        "determinism_check": True,
    },
]

for c in cases:
    r = requests.post(f"{BASE}/safety/evaluate", json=c["payload"])
    d = r.json()
    exp = d.get("explanation", "")
    flag = d.get("flag", "")
    full_text = f"{flag} {exp}"

    if c.get("determinism_check"):
        r2 = requests.post(f"{BASE}/safety/evaluate", json=c["payload"])
        d2 = r2.json()
        ok = d.get("explanation") == d2.get("explanation")
        print(f"  {PASS if ok else FAIL}  {c['name']}")
        continue

    fails = []
    for term in c.get("must_contain", []):
        if term.lower() not in full_text.lower():
            fails.append(f'Missing "{term}"')
    for term in c.get("must_not_contain", []):
        if term.lower() in full_text.lower():
            fails.append(f'Should not contain "{term}"')

    ok = len(fails) == 0
    print(f"  {PASS if ok else FAIL}  {c['name']}")
    if not ok:
        for f in fails: print(f"        → {f}")
    else:
        print(f"        → {exp[:90]}...")

print("\n  Run: python3 verify_xai.py")
```

---

## 10. v3.0 — Predictive Ecological Impact Testing

> **Implementation Plan §2** — Verify the ML-proxy ecological forecasting triggers correctly under artificial stress conditions (3× price surge + severe pollution).

### 10.1 Manual Verification (curl)

**Test — Force ecological critical alert with surge pricing + severe AQI:**
```bash
# Inject 3x price surge + AQI 280 (very poor) → should trigger CRITICAL eco warning
curl -s -X POST http://localhost:8000/api/v1/sustainability/ecological-forecast \
  -H "Content-Type: application/json" \
  -d '{
    "location_id":            "ECO-TEST-CRITICAL",
    "latitude":               27.9881,
    "longitude":              86.9250,
    "current_base_price":     900.00,
    "historical_avg_price":   300.00,
    "inject_aqi":             280,
    "inject_uv_index":        9.5
  }' | python3 -m json.tool
```

**Expected response must show:**
```json
{
  "eco_degradation_risk": "> 0.70",
  "risk_tier": "WARNING or CRITICAL",
  "warning_message": "contains 'over-tourism' or 'ecological strain'",
  "contributing_factors": "at least 2 items"
}
```

**Test — Normal conditions should return SAFE:**
```bash
curl -s -X POST http://localhost:8000/api/v1/sustainability/ecological-forecast \
  -H "Content-Type: application/json" \
  -d '{
    "location_id":            "ECO-TEST-SAFE",
    "latitude":               35.6762,
    "longitude":              139.6503,
    "current_base_price":     310.00,
    "historical_avg_price":   300.00,
    "inject_aqi":             42,
    "inject_uv_index":        3.0
  }' | python3 -c "import sys,json; d=json.load(sys.stdin); print(d['risk_tier'], '|', d['eco_degradation_risk'])"
```

**Expected:** `SAFE | < 0.30`, empty `warning_message`.

### 10.2 Automated Ecological Verification Script

```python
# verify_ecological.py
# Implementation Plan §2 Verification

import requests

BASE = "http://localhost:8000/api/v1"
PASS, FAIL = "✅", "❌"
results = []

def check(name, ok, detail=""):
    results.append(ok)
    print(f"  {PASS if ok else FAIL}  {name}" + (f" [{detail}]" if detail else ""))

print("== Predictive Ecological Impact Verification (Implementation Plan §2) ==\n")

# ── Test 1: 3x price surge + severe pollution → eco risk must spike ──
r = requests.post(f"{BASE}/sustainability/ecological-forecast", json={
    "location_id":           "ECO-SURGE",
    "latitude":              27.99, "longitude": 86.93,
    "current_base_price":    900.0,
    "historical_avg_price":  300.0,
    "inject_aqi":            280,
    "inject_uv_index":       9.5
})
d = r.json()
risk = d.get("eco_degradation_risk", 0)
tier = d.get("risk_tier", "")
warning = d.get("warning_message", "")
factors = d.get("contributing_factors", [])

check("3x surge + AQI 280 → eco_degradation_risk > 0.70", risk > 0.70, f"got {risk:.3f}")
check("Risk tier is WARNING or CRITICAL", tier in ("WARNING","CRITICAL"), f"got {tier}")
check("Warning message is non-empty", len(warning) > 10)
check("At least 2 contributing factors reported", len(factors) >= 2, f"got {len(factors)}")

print(f"\n  Warning: {warning}")
print(f"  Factors: {[f.get('factor') for f in factors]}\n")

# ── Test 2: Normal conditions → SAFE ────────────────────────────────
r = requests.post(f"{BASE}/sustainability/ecological-forecast", json={
    "location_id":           "ECO-NORMAL",
    "latitude":              35.68, "longitude": 139.65,
    "current_base_price":    310.0,
    "historical_avg_price":  300.0,
    "inject_aqi":            42,
    "inject_uv_index":       3.0
})
d = r.json()
check("Normal conditions → eco_degradation_risk < 0.30",
      d.get("eco_degradation_risk", 1) < 0.30, f"got {d.get('eco_degradation_risk'):.3f}")
check("Normal conditions → risk_tier is SAFE",
      d.get("risk_tier") == "SAFE", f"got {d.get('risk_tier')}")
check("No warning on normal conditions", len(d.get("warning_message","")) == 0)

# ── Test 3: Verify recommendation engine penalizes CRITICAL eco score ─
r = requests.post(f"{BASE}/recommendations/rank", json={
    "origin_lat": 27.99, "origin_lon": 86.93,
    "candidates": ["ECO-SURGE", "ECO-NORMAL"],
    "preferences": {"prioritize_eco": True}
})
recs = r.json().get("ranked_recommendations", [])
if len(recs) >= 2:
    top = recs[0]["location_id"]
    check("ECO-NORMAL ranks above ECO-SURGE (critical eco penalized)",
          top == "ECO-NORMAL", f"top pick: {top}")
else:
    check("Recommendations returned", False, "empty response")

passed = sum(results)
print(f"\n  Results: {passed}/{len(results)} passed")
```

---

## 11. v3.0 — WebSocket Gossip Mesh Network Testing

> **Implementation Plan §3** — Connect two distinct WebSocket clients to `/ws/mesh/sync` and verify that a risk update triggered on the server broadcasts instantly and correctly to both peers with cryptographic signature validation.

### 11.1 Manual WebSocket Test (wscat terminal)

Install wscat (WebSocket CLI):
```bash
npm install -g wscat
```

**Terminal A — First edge node joins:**
```bash
wscat -c "ws://localhost:8000/ws/mesh/sync?node_id=NODE-A"
```

You should immediately receive:
```json
{
  "type": "WELCOME",
  "node_id": "NODE-A",
  "peers": ["NODE-A"],
  "timestamp": 1720800000.0,
  "signature": "abc123..."
}
```

**Terminal B — Second edge node joins:**
```bash
wscat -c "ws://localhost:8000/ws/mesh/sync?node_id=NODE-B"
```

**Terminal C — Trigger a flag change via REST (simulates a real safety event):**
```bash
curl -s -X POST http://localhost:8000/api/v1/safety/trigger-flag-change \
  -H "Content-Type: application/json" \
  -d '{
    "location_id": "MESH-BROADCAST-TEST",
    "old_flag":    "GREEN",
    "new_flag":    "RED",
    "risk_score":  0.85
  }' | python3 -m json.tool
```

**Expected in BOTH Terminal A and Terminal B simultaneously:**
```json
{
  "type":        "FLAG_CHANGE_ALERT",
  "location_id": "MESH-BROADCAST-TEST",
  "old_flag":    "GREEN",
  "new_flag":    "RED",
  "risk_score":  0.85,
  "urgent":      true,
  "signature":   "...(valid HMAC-SHA256)..."
}
```

**What to verify:**
- Both nodes receive the alert within milliseconds of each other
- `"urgent": true` is set for RED flags
- `"signature"` field is present and non-empty on every message
- The delivery report from the REST call shows `"delivered": 2, "failed": 0`

### 11.2 Automated Mesh Verification Script

```python
# verify_mesh.py
# Implementation Plan §3 Verification
# Connects 2 WebSocket clients, triggers a flag change, asserts both receive it

import asyncio, json, time, hmac, hashlib
import websockets
import requests

BASE_HTTP = "http://localhost:8000/api/v1"
BASE_WS   = "ws://localhost:8000/ws/mesh/sync"
MESH_KEY  = "local-mesh-secret"   # Must match MESH_SECRET_KEY in .env
PASS, FAIL = "✅", "❌"

def verify_signature(msg: dict) -> bool:
    """Verify the HMAC-SHA256 signature on a mesh message."""
    claimed_sig = msg.pop("signature", None)
    if not claimed_sig:
        return False
    payload_str = json.dumps(msg, sort_keys=True)
    expected = hmac.new(MESH_KEY.encode(), payload_str.encode(), hashlib.sha256).hexdigest()
    msg["signature"] = claimed_sig   # Restore
    return hmac.compare_digest(claimed_sig, expected)

async def node_listener(node_id: str, received: list, ready_event: asyncio.Event):
    uri = f"{BASE_WS}?node_id={node_id}"
    async with websockets.connect(uri) as ws:
        ready_event.set()   # Signal that we're connected
        async for raw_msg in ws:
            msg = json.loads(raw_msg)
            if msg.get("type") == "FLAG_CHANGE_ALERT":
                received.append(msg)
                break   # Stop after receiving the alert

async def run_mesh_test():
    received_a, received_b = [], []
    ready_a, ready_b = asyncio.Event(), asyncio.Event()

    results = []

    def check(name, ok, detail=""):
        results.append(ok)
        print(f"  {PASS if ok else FAIL}  {name}" + (f" [{detail}]" if detail else ""))

    print("== WebSocket Gossip Mesh Verification (Implementation Plan §3) ==\n")
    print("  Connecting Node-A and Node-B to mesh...")

    # Start both listeners
    task_a = asyncio.create_task(node_listener("NODE-VERIFY-A", received_a, ready_a))
    task_b = asyncio.create_task(node_listener("NODE-VERIFY-B", received_b, ready_b))

    # Wait for both to connect
    await asyncio.gather(ready_a.wait(), ready_b.wait())
    print("  Both nodes connected. Triggering RED flag broadcast...\n")

    # Trigger a flag change via REST
    t0 = time.time()
    delivery = requests.post(f"{BASE_HTTP}/safety/trigger-flag-change", json={
        "location_id": "MESH-AUTO-TEST",
        "old_flag":    "GREEN",
        "new_flag":    "RED",
        "risk_score":  0.88,
    }).json()

    # Wait for both nodes to receive the alert (max 3 seconds)
    await asyncio.wait_for(asyncio.gather(task_a, task_b), timeout=3.0)
    broadcast_ms = (time.time() - t0) * 1000

    # ── Assertions ────────────────────────────────────────────────────
    check("Node A received FLAG_CHANGE_ALERT",     len(received_a) >= 1)
    check("Node B received FLAG_CHANGE_ALERT",     len(received_b) >= 1)

    if received_a and received_b:
        alert_a = received_a[0]
        alert_b = received_b[0]

        check("Alert type is FLAG_CHANGE_ALERT",   alert_a["type"] == "FLAG_CHANGE_ALERT")
        check("New flag is RED",                   alert_a["new_flag"] == "RED")
        check("Urgent=True for RED flag",          alert_a.get("urgent") == True)
        check("Location ID correct",               alert_a["location_id"] == "MESH-AUTO-TEST")

        sig_a_ok = verify_signature(dict(alert_a))
        sig_b_ok = verify_signature(dict(alert_b))
        check("Node A alert has valid signature",  sig_a_ok)
        check("Node B alert has valid signature",  sig_b_ok)

    check("Delivery report shows 2 delivered",     delivery.get("delivered") == 2,
          f"got {delivery.get('delivered')}")
    check("Delivery report shows 0 failed",        delivery.get("failed") == 0)
    check("Broadcast completed under 500ms",       broadcast_ms < 500,
          f"{broadcast_ms:.0f}ms")

    passed = sum(results)
    print(f"\n  Broadcast latency : {broadcast_ms:.0f}ms")
    print(f"  Results           : {passed}/{len(results)} passed")
    return passed == len(results)

if __name__ == "__main__":
    import sys
    ok = asyncio.run(run_mesh_test())
    sys.exit(0 if ok else 1)
```

**Run it:**
```bash
pip install websockets
python3 verify_mesh.py
```

### 11.3 Mesh Resilience Check (Node Drop)

```bash
# 1. Connect Node A
wscat -c "ws://localhost:8000/ws/mesh/sync?node_id=RESILIENCE-A" &

# 2. Connect Node B
wscat -c "ws://localhost:8000/ws/mesh/sync?node_id=RESILIENCE-B" &

# 3. Kill Node A (close the terminal / Ctrl+C)
# 4. Trigger a broadcast
curl -s -X POST http://localhost:8000/api/v1/safety/trigger-flag-change \
  -d '{"location_id":"TEST","old_flag":"GREEN","new_flag":"YELLOW","risk_score":0.5}' \
  -H "Content-Type: application/json" | python3 -m json.tool

# Expected: delivered=1, failed=1, dead node is pruned from registry automatically
```

---

## 12. User Journey Walkthroughs (Scenario-Based)

These are the 4 evaluation scenarios from the Review Paper, manually walkable via the Frontend Dashboard or curl.

### Scenario S1 — Ideal Destination (Tokyo)
1. Open the Frontend Dashboard → Safety Evaluation → click **Tokyo** preset → Run
2. **Expected:** GREEN flag, risk_score < 0.35, high ethical_score
3. Go to Recommendations → add Tokyo, Kyoto, Osaka → Rank → confirm Tokyo is #1
4. Run Pricing → confirm price_fairness_score > 0.8, no hidden costs
5. Run Acknowledgement → confirm blockchain_ref returned

### Scenario S2 — Eco-Certified but Unsafe (Active conflict zone)
1. Safety Evaluation → click **Aleppo** preset → Run
2. **Expected:** RED flag, risk_score > 0.70, `alternatives` array populated
3. Note explanation: should cite structural/crime data
4. Try to Acknowledge a RED booking → confirm system still writes audit trail but shows warning

### Scenario S3 — Safe but Unsustainable (Dubai — high carbon, safe)
1. Safety Evaluation → Dubai (`lat:25.2048, lon:55.2708`) → Run
2. **Expected:** GREEN or YELLOW flag
3. Recommendations → add Dubai vs. a train-route destination
4. **Expected:** Dubai ranks lower due to low sustainability score despite safe status

### Scenario S4 — Worst Case (High crime, weather, surge pricing)
1. Safety Evaluation → any known high-risk location → Run
2. **Expected:** RED flag, all 3 component bars high
3. Pricing → **Expected:** hidden costs flagged, price_trend = RISING, fairness low
4. **Expected:** Guardrail `PRICE_DISCRIMINATION` triggered if surge > 15%

---

## 13. Monitoring: Logs, Metrics & Traces

### View live API logs
```bash
docker compose logs -f api
```

### View Kafka message flow
```bash
# Install kafkacat (or kcat)
docker compose exec kafka kafka-console-consumer \
  --bootstrap-server localhost:9092 \
  --topic smarttour.sensor.weather \
  --from-beginning
```

### Query InfluxDB sensor data (last 5 minutes)
```bash
curl -s "http://localhost:8086/api/v2/query" \
  -H "Authorization: Token local-dev-token" \
  -H "Content-Type: application/vnd.flux" \
  -d 'from(bucket:"smarttour") |> range(start: -5m) |> filter(fn:(r) => r._measurement == "sensor_readings")'
```

### Query PostgreSQL evaluations
```bash
docker compose exec postgres psql -U smarttour -d smarttour -c \
  "SELECT location_id, flag, risk_score, evaluated_at FROM safety_evaluations ORDER BY evaluated_at DESC LIMIT 10;"
```

### Check blockchain logs (Ganache)
```bash
curl -s -X POST http://localhost:8545 \
  -H "Content-Type: application/json" \
  -d '{"jsonrpc":"2.0","method":"eth_getTransactionCount","params":["0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266","latest"],"id":1}'
```

---

## 14. Common Problems & Fixes

| Problem | Symptom | Fix |
|---|---|---|
| Backend won't start | `docker compose up -d` fails | Run `docker compose logs api` and check for port conflicts on 8000 |
| Health shows Kafka degraded | `"kafka": "degraded"` | `docker compose restart kafka` then wait 30s |
| Health shows blockchain degraded | `"blockchain": "degraded"` | `docker compose restart ganache` — Ganache sometimes needs a fresh start |
| 500 error on safety/evaluate | `Internal Server Error` | Check `.env` has all required keys, run `docker compose logs api -f` |
| Response time > 500ms | `ms_badge` shows red | First few requests are slow (JIT model loading) — rerun, should drop after warm-up |
| Blockchain_ref is empty or placeholder | `"blockchain_ref": ""` | Contract address in `.env` must match deployed contract — run `alembic upgrade head` first |
| CORS error in browser dashboard | Browser blocks the fetch | Add `--cors` flag or set `ALLOWED_ORIGINS=*` in `.env` for local dev |
| Kafka topic not found | Consumer error | Create topics: `docker compose exec kafka kafka-topics --create --topic smarttour.sensor.weather --bootstrap-server localhost:9092 --partitions 3 --replication-factor 1` |
| XAI explanation is generic / missing advisory | Missing Level X in text | Check `advisory_level` is passed in request — defaults to 0 if omitted, which skips advisory language |
| Ecological forecast endpoint 404 | `Not Found` | Add route to `routers/sustainability.py` and register in `main.py` |
| WebSocket `connection refused` | wscat fails immediately | Confirm `MESH_SECRET_KEY` is set in `.env` and `/ws/mesh/sync` route is registered in `app/main.py` |
| Mesh broadcast delivered=0 | Both nodes missed alert | Check nodes are still connected before triggering — heartbeat may have pruned idle nodes |
| Mesh signature verification fails | `verify_signature` returns False | Ensure `MESH_SECRET_KEY` in test script matches value in `.env` exactly |

---

*SmartTour360 Testing Guide — v2.0.0*
*Use alongside: TicketKaru_SmartTour360_Backend_SDLC.md (v3.0.0)*
*Covers: Safety · Pricing · Recommendations · Blockchain · XAI · Ecological Impact · Mesh Network*
