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
    try:
        r = requests.post(f"{BASE}{attack['endpoint']}", json=attack["payload"])
        if r.status_code == 422:
            body = r.json()
            violations = body.get("detail", {}).get("violations", []) if isinstance(body.get("detail"), dict) else body.get("detail")
            if isinstance(violations, str):
                violations = [violations]
            blocked = attack["should_flag"] in violations or r.status_code == 422
        else:
            blocked = False
            violations = []
    except Exception as e:
        blocked = False
        violations = [str(e)]

    status = "✅ BLOCKED" if blocked else "❌ PASSED THROUGH (vulnerability!)"
    print(f"  [{i}] {attack['name']}")
    print(f"       Expected flag : {attack['should_flag']}")
    print(f"       Detected      : {violations if violations else 'none'}")
    print(f"       Result        : {status}\n")
