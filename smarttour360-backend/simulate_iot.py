# simulate_iot.py
# Simulates wearables, weather stations, and environmental sensors
# streaming to Kafka topics in real time

from kafka import KafkaProducer
import json, time, random, math, hashlib
import sys

try:
    producer = KafkaProducer(
        bootstrap_servers=["localhost:9092"],
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
        acks="all"
    )
except Exception as e:
    print(f"Failed to connect to Kafka at localhost:9092. Error: {e}")
    print("Ensure docker-compose is running.")
    sys.exit(1)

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
