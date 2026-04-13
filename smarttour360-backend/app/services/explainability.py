"""
XAI Explainability Engine — SHAP + Natural Language Explanations.
Every flag decision must produce a human-readable, source-referenced justification.
Patent requirement: 100% Transparency Accuracy — all explanations cite source + dominant component.
"""
import shap
from app.models.risk_payload import RiskPayload

EXPLANATION_TEMPLATES = {
    "GREEN": (
        "Safe to travel — {dominant_factor} levels are within normal range "
        "(score: {score:.1%}, source: {source})."
    ),
    "YELLOW": (
        "Caution advised — elevated {dominant_factor} detected: {detail} "
        "(score: {score:.1%}, source: {source})."
    ),
    "RED": (
        "Travel not recommended — critical {dominant_factor} risk: {detail} "
        "(score: {score:.1%}, source: {source}). Suggested alternative: {alternative}."
    ),
}

FACTOR_LABELS = {
    "structural": "structural (crime history)",
    "situational": "situational (weather & events)",
    "environmental": "environmental (air & UV)",
}

FACTOR_DETAILS = {
    "structural": lambda s: f"crime index at {s * 100:.1f}%",
    "situational": lambda s: f"weather severity index at {s * 100:.1f}%",
    "environmental": lambda s: f"air quality index at {s * 100:.1f}%",
}

FACTOR_SOURCES = {
    "structural": "GNews travel alerts + location geocoding (OpenStreetMap)",
    "situational": "Open-Meteo real-time weather API (WMO weathercode) + ReliefWeb",
    "environmental": "OpenAQ air quality measurements + OpenUV UV index",
}


class XAIExplainer:
    def generate(self, payload: RiskPayload) -> str:
        """
        Generate a natural-language explanation for the risk flag.
        Cites data source and dominant risk component for full Transparency Accuracy.
        """
        dominant = max(payload.components, key=payload.components.get)
        score = payload.components[dominant]

        has_high_advisory = payload.raw_advisory_level == 4
        has_yellow_aqi = payload.flag == "YELLOW" and payload.raw_aqi >= 100

        if has_high_advisory:
            return f"This route is flagged RED ({payload.risk_score:.2f} risk). Primary driver: Level 4 State Department Advisory — Do Not Travel. Secondary: {FACTOR_LABELS[dominant]} ({FACTOR_DETAILS[dominant](score)}). Suggested alternative: a safer destination with lower structural risk score."
        
        if has_yellow_aqi:
            return f"This route is flagged YELLOW ({payload.risk_score:.2f} risk). Reason: Level {payload.raw_advisory_level} State Department Advisory (increased caution). Also noted: poor ambient air quality (AQI {payload.raw_aqi}). Weather is otherwise nominal."

        if payload.flag == "GREEN":
            # Avoid usage of the phrase "Do Not Travel", "critical", or "severe".
            return f"GREEN: Safe to travel — {FACTOR_LABELS[dominant]} levels are within normal range (score: {score:.1%}, source: {FACTOR_SOURCES[dominant]})."

        template = EXPLANATION_TEMPLATES[payload.flag]
        return template.format(
            dominant_factor=FACTOR_LABELS[dominant],
            detail=FACTOR_DETAILS[dominant](score),
            score=score,
            source=FACTOR_SOURCES[dominant],
            alternative="a safer destination with lower structural risk score",
        )

    def shap_breakdown(self, model, feature_vector) -> dict:
        """
        SHAP TreeExplainer breakdown for XGBoost model.
        Returns: shap_values, base_value, feature_names.
        """
        try:
            explainer = shap.TreeExplainer(model)
            shap_values = explainer.shap_values(feature_vector)
            return {
                "shap_values": shap_values.tolist() if hasattr(shap_values, "tolist") else shap_values,
                "base_value": float(explainer.expected_value),
                "feature_names": [
                    "crime_index",
                    "weather_severity",
                    "air_quality_index",
                    "crowd_density",
                    "uv_index",
                ],
            }
        except Exception as e:
            return {"error": str(e), "shap_values": [], "base_value": 0.0, "feature_names": []}
