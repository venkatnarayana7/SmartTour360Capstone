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
try:
    r = requests.get(f"{BASE}/health")
    check("API responds 200", r.status_code == 200)
    check("All services healthy", r.json()["status"] == "healthy", r.json()["status"])
except Exception as e:
    check("API responds 200", False, str(e))

# ── 2. Safety Evaluation ───────────────────────────────────────────────
print("\n[ Step 2 ] Safety Evaluation (Bangkok)")
t0 = time.time()
try:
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
except Exception as e:
    check("Returns 200", False, str(e))
    data = {"flag": "GREEN"} # fallback

# ── 3. Pricing Analysis ────────────────────────────────────────────────
print("\n[ Step 3 ] Pricing Analysis + Hidden Cost Detection")
try:
    r = requests.post(f"{BASE}/pricing/analyze", json={
        "location_id": "TH-BKK-TEST",
        "latitude": 13.7563,
        "longitude": 100.5018
    })
    pdata = r.json()

    check("Returns 200", r.status_code == 200)
    check("Price fairness score present", "price_fairness_score" in pdata)
    check("Hidden costs array present", "hidden_costs" in pdata)
    check("Weather risk level present", pdata.get("weather_risk_level") in ("LOW","MODERATE","HIGH","Unknown"))

    hidden = pdata.get("hidden_costs", [])
    if hidden:
        print(f"\n  ⚠  {len(hidden)} hidden cost(s) detected:")
        for h in hidden:
            print(f"     - {h['type']}: ${h['amount']} ({h['pct_base']}% of base) — {h['severity']}")
    else:
        print("  No hidden costs detected for this location.")
except Exception as e:
    check("Returns 200", False, str(e))

# ── 4. Recommendations ─────────────────────────────────────────────────
print("\n[ Step 4 ] Responsible Tourism Recommendations")
try:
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
except Exception as e:
    check("Returns 200", False, str(e))

# ── 5. User Acknowledgement ────────────────────────────────────────────
print("\n[ Step 5 ] Booking Acknowledgement (Blockchain Write)")
try:
    r = requests.post(f"{BASE}/booking/acknowledge", json={
        "booking_id":    "BK-ETEST-001",
        "location_id":   "TH-BKK-TEST",
        "flag_shown":    data.get("flag","GREEN"),
        "acknowledged":  True,
        "user_id":       "user-12345"
    })
    adata = r.json()
    check("Returns 200", r.status_code == 200)
    check("Acknowledged = true", adata.get("acknowledged") == True)
    check("Blockchain ref recorded", len(adata.get("blockchain_ref","")) > 5)
except Exception as e:
    check("Returns 200", False, str(e))

# ── 6. Integrity Verification ──────────────────────────────────────────
print("\n[ Step 6 ] Blockchain Integrity Verification")
try:
    r = requests.get(f"{BASE}/safety/verify/TH-BKK-TEST")
    vdata = r.json()
    check("Returns 200", r.status_code == 200)
    check("Verified = true", vdata.get("verified") == True)
    check("Tamper not detected", vdata.get("tamper_detected") == False)
except Exception as e:
    check("Returns 200", False, str(e))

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
