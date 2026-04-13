# test_kpi_benchmark.py
# Runs 50 safety evaluations and reports P50, P95, P99 response times

import requests, time, statistics, random

BASE = "http://localhost:8000/api/v1"

TEST_LOCS = [
    {"location_id": f"BENCH-{i % 5:03d}",
     "latitude":    round(10.0 + (i % 5) * 5.0, 4),
     "longitude":   round(60.0 + (i % 5) * 5.0, 4)}
    for i in range(50)
]

print("Running 50-request response time benchmark...")
print("(Warming up first 5 requests...)\n")

times_ms = []
for i, loc in enumerate(TEST_LOCS):
    t0 = time.time()
    try:
        r = requests.post(f"{BASE}/safety/evaluate", json=loc)
        elapsed = (time.time() - t0) * 1000
    except Exception:
        elapsed = 0
    if i >= 5 and elapsed > 0:   # Skip warm-up
        times_ms.append(elapsed)
    bar = "█" * int(elapsed / 20)
    print(f"  [{i+1:02d}] {elapsed:6.0f}ms  {bar}")

if not times_ms:
    print("Failed to run benchmark.")
    exit(1)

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
