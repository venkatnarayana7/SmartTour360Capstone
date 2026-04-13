import time
import requests

def test_latencies(prefix=""):
    try:
        t0 = time.time()
        r = requests.post("http://127.0.0.1:8000/api/v1/pricing/analyze", json={"location_id": "JFK-LHR-01", "latitude": 51.5, "longitude": -0.1})
        print(f"{prefix} Pricing Latency: {(time.time() - t0)*1000:.2f} ms :: {r.status_code}")

        t0 = time.time()
        r = requests.post("http://127.0.0.1:8000/api/v1/recommendations/rank", json={"origin_lat": 40.7, "origin_lon": -74.0, "candidates": ["TH-BKK-01", "JP-TYO-02", "FR-CDG-03"]})
        print(f"{prefix} Recommendations Latency: {(time.time() - t0)*1000:.2f} ms :: {r.status_code}")
    except Exception as e:
        print("Error:", e)

print("First Pass (Cold Cache):")
test_latencies("Cold")
print("\nSecond Pass (Warm Cache):")
test_latencies("Warm")
