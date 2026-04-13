import requests
import sys

URL = "http://localhost:8000/api/v1/sustainability/ecological-forecast"
LOG_FILE = "eco_results.txt"

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg)

def run_test(name, payload, checks, not_checks=[]):
    log(f"Running {name}...")
    resp = requests.post(URL, json=payload)
    if resp.status_code != 200:
        log(f"FAILED: Status {resp.status_code}\n{resp.text}")
        sys.exit(1)
        
    data = resp.json()
    risk = data.get("eco_degradation_risk", 0)
    tier = data.get("risk_tier", "UNKNOWN")
    msg = data.get("warning_message", "")
    
    log(f"Risk: {risk}, Tier: {tier}, Msg: {msg}")
    
    for k, check_func in checks.items():
        if not check_func(data):
            log(f"FAIL: Assertion failed for '{k}'")
            sys.exit(1)
    log("PASS\n")

if __name__ == "__main__":
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
        
    run_test("Test 1: 3x Surge + High AQI + High UV (CRITICAL)", 
             {"location_id": "ECO-01", "latitude": 45.4, "longitude": 12.3, "current_base_price": 450, "historical_avg_price": 150, "inject_aqi": 120, "inject_uv_index": 8},
             checks={
                 "Risk > 0.70": lambda d: d["eco_degradation_risk"] > 0.70,
                 "Tier == CRITICAL": lambda d: d["risk_tier"] == "CRITICAL",
                 "Has Factors": lambda d: len(d.get("contributing_factors", [])) > 0
             })
             
    run_test("Test 2: Normal Load (SAFE)", 
             {"location_id": "ECO-02", "latitude": 0, "longitude": 0, "current_base_price": 150, "historical_avg_price": 150, "inject_aqi": 40, "inject_uv_index": 3},
             checks={
                 "Risk < 0.30": lambda d: d["eco_degradation_risk"] < 0.30,
                 "Tier == SAFE": lambda d: d["risk_tier"] == "SAFE"
             })
             
    log("ALL TESTS PASSED!")
