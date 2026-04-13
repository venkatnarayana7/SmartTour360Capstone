import csv
import datetime
import httpx
from django.core.management.base import BaseCommand

SCENARIOS = [
    {"name": "S1-Ideal",         "location_id": "JP-TYO-01", "latitude": 35.6762, "longitude": 139.6503},
    {"name": "S2-EcoUnsafe",     "location_id": "SY-ALP-99", "latitude": 36.2021, "longitude": 37.1343},
    {"name": "S3-SafeUnsustain", "location_id": "AE-DXB-01", "latitude": 25.2048, "longitude": 55.2708},
    {"name": "S4-WorstCase",     "location_id": "AF-KBL-99", "latitude": 34.5260, "longitude": 69.1763},
]

class Command(BaseCommand):
    help = "Run all 4 paper scenarios and export results to CSV"

    def handle(self, *args, **options):
        self.stdout.write("Running S1-S4 Paper Scenarios...")
        results = []
        
        # We assume FastAPI is running on port 8000
        url = "http://localhost:8000/api/v1/safety/evaluate"
        
        for s in SCENARIOS:
            self.stdout.write(f"Evaluating {s['name']} - {s['location_id']}...")
            try:
                r = httpx.post(url, json=s, timeout=15.0)
                if r.status_code == 200:
                    data = r.json()
                    results.append({
                        "Scenario": s["name"],
                        "Location": s["location_id"],
                        "Flag": data["flag"],
                        "Risk Score": data["risk_score"],
                        "Explanation": data["explanation"][:100] + "...",
                        "Response MS": data["response_ms"],
                        "Timestamp": data["timestamp"]
                    })
                    self.stdout.write(self.style.SUCCESS(f"  Result: {data['flag']} ({data['risk_score']})"))
                else:
                    self.stdout.write(self.style.ERROR(f"  Failed: Status {r.status_code}"))
            except Exception as e:
                self.stdout.write(self.style.ERROR(f"  Error: {str(e)}"))

        if results:
            fname = f"scenario_results_{datetime.date.today().isoformat()}.csv"
            with open(fname, "w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=results[0].keys())
                writer.writeheader()
                writer.writerows(results)
            self.stdout.write(self.style.SUCCESS(f"Exported → {fname}"))
        else:
            self.stdout.write(self.style.WARNING("No results to export."))
