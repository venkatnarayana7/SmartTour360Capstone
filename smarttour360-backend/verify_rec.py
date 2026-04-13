import requests
import json
import traceback

BASE_URL = "http://localhost:8000/api/v1"

def test_health():
    print("Testing /health...")
    try:
        r = requests.get(f"{BASE_URL}/health")
        print(f"Health Status: {r.status_code}")
        print(f"Health Response: {r.text}")
        return r.status_code == 200
    except Exception as e:
        print(f"Health Check Failed: {e}")
        return False

def test_rank():
    print("\nTesting /recommendations/rank...")
    payload = {
        "origin_lat": 28.61,
        "origin_lon": 77.20,
        "candidates": ["IN-DEL-01", "IN-JAI-02", "IN-GOA-04"],
        "preferences": {"prioritize_eco": True}
    }
    try:
        r = requests.post(f"{BASE_URL}/recommendations/rank", json=payload)
        print(f"Rank Status: {r.status_code}")
        if r.status_code == 200:
            data = r.json()
            recs = data.get('ranked_recommendations', [])
            print(f"Count: {len(recs)}")
            if recs:
                top = recs[0]
                print(f"Top Pick: {top['location_id']} (Score: {top['overall_score']})")
                print(f"Rationale: {top['rationale']}")
            else:
                print("!! No recommendations returned !!")
        else:
            print(f"Error Response: {r.text}")
    except Exception as e:
        print(f"Request Failed: {e}")
        traceback.print_exc()

if __name__ == "__main__":
    if test_health():
        test_rank()
    else:
        print("Server appears to be down or unreachable.")
