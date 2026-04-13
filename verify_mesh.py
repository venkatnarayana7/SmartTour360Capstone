import asyncio
import requests
import json
import sys

# Attempt importing websockets, exit gracefully if unavailable (though FastAPI usually brings it)
try:
    import websockets
except ImportError:
    print("Please pip install websockets for this test.")
    sys.exit(1)

LOG_FILE = "mesh_results.txt"

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")
    print(msg)

async def run_mesh_test():
    with open(LOG_FILE, "w", encoding="utf-8") as f:
        f.write("")
        
    uri = "ws://localhost:8000/ws/mesh/sync?node_id=NODE-TEST-1"
    
    log("Connecting to Mesh WebSocket...")
    try:
        async with websockets.connect(uri) as ws:
            log("Connected.")
            # 1. Verify Welcome
            welcome_str = await ws.recv()
            welcome = json.loads(welcome_str)
            
            if welcome.get("type") != "WELCOME":
                log("FAIL: Expected WELCOME message")
                sys.exit(1)
            if "signature" not in welcome:
                log("FAIL: WELCOME missing HMAC signature")
                sys.exit(1)
            log(f"Received signed WELCOME. Signature: {welcome['signature'][:10]}...")
            
            # 2. Trigger Flag
            log("Triggering FLAG_CHANGE via HTTP...")
            payload = {
                "location_id": "LOC-123",
                "old_flag": "YELLOW",
                "new_flag": "RED",
                "risk_score": 0.85
            }
            resp = requests.post("http://localhost:8000/api/v1/safety/trigger-flag-change", json=payload)
            if resp.status_code != 200:
                log(f"FAIL: HTTP Trigger failed {resp.status_code}: {resp.text}")
                sys.exit(1)
                
            trigger_data = resp.json()
            if trigger_data.get("delivered", 0) < 1:
                log("FAIL: API reported 0 delivered messages, but WS is open.")
                sys.exit(1)
                
            # 3. Verify Broadcast Over WS
            alert_str = await asyncio.wait_for(ws.recv(), timeout=3.0)
            alert = json.loads(alert_str)
            
            if alert.get("type") != "FLAG_CHANGE_ALERT":
                log(f"FAIL: Expected FLAG_CHANGE_ALERT, got {alert.get('type')}")
                sys.exit(1)
            if "signature" not in alert:
                log("FAIL: Broadcast missing HMAC signature")
                sys.exit(1)
            if alert.get("new_flag") != "RED":
                log("FAIL: Payload data mutation detected.")
                sys.exit(1)
                
            log(f"Received signed FLAG_CHANGE_ALERT. Signature: {alert['signature'][:10]}...")
            log("PASS")
            log("\nALL TESTS PASSED!")
            
    except Exception as e:
        log(f"Exception during test: {e}")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(run_mesh_test())
