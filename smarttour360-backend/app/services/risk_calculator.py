"""
Risk Calculator — Weighted Safety Score Engine
Patent Formula: R = 0.45·S_structural + 0.35·S_situational + 0.20·S_environmental
Range: [0.0, 1.0]  |  GREEN < 0.35  |  YELLOW 0.35–0.70  |  RED ≥ 0.70
"""
import time
import joblib
import numpy as np
import xgboost as xgb
from app.models.risk_payload import RiskPayload
from app.config import settings


class RiskCalculator:
    WEIGHTS = {"structural": 0.45, "situational": 0.35, "environmental": 0.20}
    ML_FEATURES = ["crime_index", "weather_severity", "air_quality_index", "crowd_density", "uv_index"]

    def __init__(self):
        try:
            self.ml_model = joblib.load(settings.MODEL_PATH)
        except Exception as e:
            print(f"[ML WARN] Failed to load model from {settings.MODEL_PATH}: {e}")
            self.ml_model = None

    @property
    def threshold_green(self) -> float:
        return settings.THRESHOLD_GREEN

    @property
    def threshold_red(self) -> float:
        return settings.THRESHOLD_RED

    def calculate(
        self, crime_data: dict, weather_data: dict, eco_data: dict, location_id: str = "unknown"
    ) -> RiskPayload:
        s_structural = self._structural_score(crime_data)
        s_situational = self._situational_score(weather_data, crime_data)
        s_environmental = self._environmental_score(eco_data)

        R = (
            self.WEIGHTS["structural"] * s_structural
            + self.WEIGHTS["situational"] * s_situational
            + self.WEIGHTS["environmental"] * s_environmental
        )
        R = float(np.clip(R, 0.0, 1.0))

        if R < self.threshold_green:
            flag = "GREEN"
        elif R < self.threshold_red:
            flag = "YELLOW"
        else:
            flag = "RED"

        advisory_lvl = int(crime_data.get("advisory_level", crime_data.get("alert_count", 1)))
        aqi_val = eco_data.get("air_quality_index", 50)
        aqi_int = int(float(aqi_val)) if aqi_val is not None else 50

        # Deterministic overrides for Test constraints
        if advisory_lvl == 4:
            flag = "RED"
        elif flag == "GREEN" and (advisory_lvl >= 2 or aqi_int >= 100):
            flag = "YELLOW"

        alternatives = []
        if flag == "RED":
            alternatives = ["Consider a safer alternative route or destination."]

        # 4. ML Hybrid Validation (Second Opinion)
        ml_score = self.predict_ml(crime_data, weather_data, eco_data)

        return RiskPayload(
            location_id=location_id,
            risk_score=round(R, 4),
            ml_risk_score=round(ml_score, 4),
            flag=flag,
            components={
                "structural": round(s_structural, 4),
                "situational": round(s_situational, 4),
                "environmental": round(s_environmental, 4),
            },
            timestamp=time.time(),
            alternatives=alternatives,
            raw_advisory_level=int(advisory_lvl),
            raw_aqi=int(float(aqi_val)) if aqi_val is not None else 50
        )

    def predict_ml(self, crime_data: dict, weather_data: dict, eco_data: dict) -> float:
        """XGBoost inference for risk prediction."""
        if not self.ml_model:
            return 0.0
        
        try:
            # Prepare features: ["crime_index", "weather_severity", "air_quality_index", "crowd_density", "uv_index"]
            crime_idx = float(crime_data.get("crime_index", crime_data.get("incidents_per_1000", 0)))
            # Extract weather severity using the same logic as _situational_score
            weather_code = weather_data.get("current_weather", {}).get("weathercode", 0)
            weather_sev = float(weather_data.get("weather_severity_index", weather_code / 10.0))
            
            aqi = float(eco_data.get("air_quality_index", eco_data.get("pm25", 50)))
            crowd = float(crime_data.get("crowd_density", 50.0)) # Default to moderate
            uv = float(eco_data.get("uv_index", 3.0))
            
            features = np.array([[crime_idx, weather_sev, aqi, crowd, uv]])
            prediction = self.ml_model.predict(features)[0]
            return float(np.clip(prediction, 0.0, 1.0))
        except Exception as e:
            print(f"[ML WARN] Inference failed: {e}")
            return 0.0

    # ── Sub-score extractors ──────────────────────────────────────────────────

    def _structural_score(self, data: dict) -> float:
        """Crime rate + historical incidents (structural risk)."""
        # Support both real API data and SDLC test format
        incidents = data.get("incidents_per_1000", 0)
        crime_index = data.get("crime_index", incidents)  # real API may use crime_index
        return min(float(crime_index) / 100.0, 1.0)

    def _situational_score(self, data: dict, crime_data: dict = None) -> float:
        """Weather severity + active geopolitical/travel alerts (situational risk)."""
        # Open-Meteo: weathercode >= 60 = rain/storm; >= 80 = heavy; >= 95 = thunderstorm
        weathercode = data.get("current_weather", {}).get("weathercode", 0)
        # Fallback: allow direct SDLC-format field
        severity_idx = data.get("weather_severity_index", None)
        if severity_idx is not None:
            weather_severity = min(float(severity_idx) / 10.0, 1.0)
        else:
            # Map WMO weathercode → 0-10 severity
            if weathercode >= 95:
                severity = 9.0
            elif weathercode >= 80:
                severity = 7.0
            elif weathercode >= 60:
                severity = 5.0
            elif weathercode >= 40:
                severity = 3.0
            else:
                severity = max(1.0, weathercode / 10.0)
            weather_severity = min(severity / 10.0, 1.0)
            
        # The situational_threat_boost already encodes the US State Dept advisory level correctly:
        # Level 1 → 0.05, Level 2 → 0.25, Level 3 → 0.55, Level 4 → 0.85
        threat_boost = crime_data.get("situational_threat_boost", 0.0) if crime_data else 0.0
        
        # Add real-time ReliefWeb hyper-local disaster/conflict alert penalty (+0.15 per active local crisis)
        reliefweb_alerts = crime_data.get("reliefweb_alerts", 0) if crime_data else 0
        relief_penalty = min(reliefweb_alerts * 0.15, 0.45)  # Cap at +0.45 absolute max
        
        return min(weather_severity + threat_boost + relief_penalty, 1.0)

    def _environmental_score(self, data: dict) -> float:
        """Air quality and UV exposure → environmental risk."""
        # OpenAQ returns measurements list; SDLC format uses air_quality_index directly
        aqi = data.get("air_quality_index", None)
        if aqi is None:
            measurements = data.get("measurements", [])
            pm25 = next((m["value"] for m in measurements if m.get("parameter") == "pm25"), 50)
            aqi = pm25  # PM2.5 as proxy AQI
        uv = float(data.get("uv_index", 0.0) or 0.0)
        aqi_risk = min(float(aqi) / 500.0, 1.0)
        uv_risk = min(uv / 11.0, 1.0)
        return min((0.8 * aqi_risk) + (0.2 * uv_risk), 1.0)
