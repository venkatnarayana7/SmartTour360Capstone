import requests
import sys

URL = "http://localhost:8000/api/v1/safety/evaluate"

LOG_FILE = "xai_results.txt"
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
    expl = data["explanation"]
    flag = data["flag"]
    log(f"Explanation: {expl}")
    log(f"Flag: {flag}")
    
    for check in checks:
        if check not in expl and check != flag:
            log(f"FAIL: Missing '{check}' in explanation/flag")
            sys.exit(1)
    for nc in not_checks:
        if nc in expl:
            log(f"FAIL: Found forbidden '{nc}' in explanation")
            sys.exit(1)
    log("PASS\n")

if __name__ == "__main__":
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
        
    run_test("Test 1: Level 4 Advisory", 
             {"location_id": "T1", "latitude": 0, "longitude": 0, "advisory_level": 4},
             checks=["Level 4", "RED", "Do Not Travel"])
    
    run_test("Test 2: Level 2 + High AQI", 
             {"location_id": "T2", "latitude": 0, "longitude": 0, "advisory_level": 2, "inject_aqi": 110},
             checks=["YELLOW", "AQI", "Level 2"],
             not_checks=["Do Not Travel"])
    
    run_test("Test 3: Level 1 (GREEN)", 
             {"location_id": "T3", "latitude": 0, "longitude": 0, "advisory_level": 1},
             checks=["GREEN"],
             not_checks=["critical", "Do Not Travel", "Level 4"])
             
    log("ALL TESTS PASSED!")
