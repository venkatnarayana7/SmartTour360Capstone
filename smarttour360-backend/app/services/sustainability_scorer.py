"""
Sustainability Scorer — Carbon Footprint + Eco Index.
Patent (§5.2): SustainabilityIndex(%) = ((Baseline - Recommended) / Baseline) × 100
Transport CO₂: flight=255, train=41, bus=89, car=171 g/passenger-km.
Eco-certified hotel: -20% modifier.
"""
import math

TRANSPORT_CO2_G_PER_KM = {
    "flight": 255,
    "train":  41,
    "bus":    89,
    "car":    171,
}
ECO_HOTEL_MODIFIER = 0.80    # 20% reduction for eco-certified accommodation


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance between two GPS coords (WGS84)."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    return R * 2 * math.asin(math.sqrt(a))


def calculate_carbon_footprint(route: dict) -> float:
    """
    Returns carbon footprint in kg CO₂e for a given route.
    Required fields: origin_lat, origin_lon, dest_lat, dest_lon, transport_mode.
    Optional: eco_certified_hotel (bool).
    """
    dist_km = haversine_km(
        route["origin_lat"], route["origin_lon"],
        route["dest_lat"],   route["dest_lon"],
    )
    mode = route.get("transport_mode", "flight")
    co2_g = dist_km * TRANSPORT_CO2_G_PER_KM.get(mode, 255)
    if route.get("eco_certified_hotel", False):
        co2_g *= ECO_HOTEL_MODIFIER
    return round(co2_g / 1000, 3)      # kg CO₂e


def sustainability_index(baseline_kg: float, recommended_kg: float) -> float:
    """
    SustainabilityIndex > 0  → recommended route is greener than baseline.
    SustainabilityIndex = 0  → no improvement.
    SustainabilityIndex < 0  → warning: higher impact than average.
    """
    if baseline_kg == 0:
        return 0.0
    return round(((baseline_kg - recommended_kg) / baseline_kg) * 100, 2)


class SustainabilityScorer:
    def predict_ecological_impact(self, current_price: float, historical_price: float, aqi: float, uv: float) -> dict:
        """
        Calculate eco_degradation_risk [0.0, 1.0].
        A 3x price surge proxy implies massive over-tourism.
        Combined with high AQI/UV, produces a CRITICAL risk tier.
        """
        surge_ratio = current_price / max(historical_price, 1.0)
        
        # Base crowd risk (peaks linearly after 1.5x surge)
        crowd_risk = min(max((surge_ratio - 1.0) / 2.0, 0.0), 1.0)
        
        # Environmental stressors
        aqi_risk = min(aqi / 500.0, 1.0)
        uv_risk = min(uv / 11.0, 1.0)
        
        # Weighted forecast: 60% crowd density, 25% air quality, 15% UV
        eco_degradation_risk = (0.60 * crowd_risk) + (0.25 * aqi_risk) + (0.15 * uv_risk)
        eco_degradation_risk = min(float(eco_degradation_risk), 1.0)
        
        tier = "SAFE"
        msg = "Ecological impact forecast is stable."
        if eco_degradation_risk >= 0.70:
            tier = "CRITICAL"
            msg = "Warning: Imminent over-tourism critical spike combined with environmental stress. Ecological degradation highly likely."
        elif eco_degradation_risk >= 0.40:
            tier = "WARNING"
            msg = "Elevated crowd density acting as a compounding stressor on the local environment."
            
        contributing_factors = [
            {"factor": "Price Surge Crowd Proxy", "value": round(surge_ratio, 2), "impact": "High" if surge_ratio > 2.0 else "Low"},
            {"factor": "Air Quality Index", "value": round(aqi, 1), "impact": "High" if aqi > 100 else "Low"}
        ]
        
        return {
            "eco_degradation_risk": round(eco_degradation_risk, 4),
            "risk_tier": tier,
            "warning_message": msg,
            "contributing_factors": contributing_factors
        }

