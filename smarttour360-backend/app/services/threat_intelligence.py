"""
Threat Intelligence — Static Country-Level Risk Baseline.
Based on real-world travel advisories (UK FCDO, US State Dept, AU DFAT).
Updated: March 2026.

Scores are pre-computed structural risk additions (0.0 - 1.0).
This supplements live GNews API data when the free tier returns 0 articles.
"""

# Country-code -> (structural_risk_boost, situational_risk_boost, label)
# Scores represent ADDITIONAL risk on top of weather/AQI computation
COUNTRY_THREAT_DB = {
    # ── Active Conflict / Wars ─────────────────────────────────────────────
    "SY": (0.95, 0.95, "Active Civil War. Do Not Travel."),
    "UA": (0.85, 0.90, "Active War Zone. Do Not Travel."),
    "RU": (0.75, 0.80, "Ongoing War. High Risk."),
    "YE": (0.90, 0.90, "Active Civil War & Humanitarian Crisis. Do Not Travel."),
    "LY": (0.85, 0.85, "Active Armed Conflict. Do Not Travel."),
    "ML": (0.80, 0.75, "Active Terrorism & Armed Conflict."),
    "SD": (0.80, 0.80, "Active Civil War. Do Not Travel."),
    "MM": (0.70, 0.75, "Military Coup / Civil Conflict. Avoid."),
    "AF": (0.95, 0.95, "Extremely High Risk. Taliban Control. Do Not Travel."),
    "IQ": (0.80, 0.85, "Active Terrorism. High Risk."),
    "SO": (0.90, 0.90, "Active Conflict & Terrorism. Do Not Travel."),
    "SS": (0.85, 0.85, "Active Civil War. Do Not Travel."),
    "CF": (0.80, 0.80, "Armed Conflict & Terrorism. Do Not Travel."),
    "CD": (0.75, 0.75, "Armed Conflict in Eastern Regions. High Risk."),
    "NG": (0.65, 0.65, "Terrorism (Boko Haram) in North. High Risk."),
    "PK": (0.60, 0.65, "Active Terrorism in NW Regions. Exercise Caution."),
    "ET": (0.65, 0.70, "Armed Conflict. Do Not Travel to Tigray."),
    "IQ": (0.78, 0.80, "Terrorism & Militias. Avoid."),
    # ── High Geopolitical Tension ──────────────────────────────────────────
    "IR": (0.70, 0.72, "Very High Tension. Risk of Arbitrary Detention."),
    "KP": (0.95, 0.90, "No Entry. Extremely High Risk."),
    "VE": (0.70, 0.68, "Political Crisis & Crime. High Risk."),
    "AE": (0.35, 0.40, "Regional Conflict Risk. Exercise Caution."),  # Dubai/UAE
    "IL": (0.60, 0.65, "Active Conflict with Gaza. High Risk."),
    "PS": (0.90, 0.92, "Active War Zone — Gaza. Do Not Travel."),
    "LB": (0.68, 0.72, "Regional Conflict Spillover. High Risk."),
    "BY": (0.60, 0.55, "Authoritarian Crackdown. Avoid."),
    "HT": (0.78, 0.75, "Gang Violence. Do Not Travel."),
    "MX": (0.50, 0.48, "High Crime Areas. Exercise Caution."),
    # ── Moderate Risk ─────────────────────────────────────────────────────
    "BD": (0.40, 0.35, "Political Instability. Caution Advised."),
    "EG": (0.40, 0.38, "Terrorism Risk. Exercise Caution."),
    "TN": (0.35, 0.32, "Terrorism Risk. Exercise Caution."),
    "KE": (0.42, 0.38, "Terrorism & Crime. Exercise Caution."),
    "PH": (0.42, 0.40, "Terrorism in Mindanao. Exercise Caution."),
    "TR": (0.40, 0.42, "Terrorism Risk. Exercise Caution."),
    "CO": (0.48, 0.44, "FARC Activity. Exercise Caution."),
    # ── Generally Safe ─────────────────────────────────────────────────────
    "IN": (0.10, 0.08, "Generally Safe. Standard Precautions Advised."),
    "JP": (0.02, 0.03, "Very Safe. Standard Precautions."),
    "SG": (0.01, 0.02, "Extremely Safe."),
    "AU": (0.03, 0.02, "Very Safe."),
    "NZ": (0.02, 0.02, "Very Safe."),
    "DE": (0.05, 0.04, "Generally Safe."),
    "FR": (0.08, 0.10, "Generally Safe. Terrorism Risk in Public Areas."),
    "GB": (0.06, 0.08, "Generally Safe."),
    "US": (0.08, 0.06, "Generally Safe. Crime Varies by City."),
    "CA": (0.04, 0.03, "Very Safe."),
    "TH": (0.18, 0.15, "Generally Safe. Political Instability Risk."),
    "IT": (0.06, 0.05, "Generally Safe."),
    "ES": (0.06, 0.05, "Generally Safe."),
    "CN": (0.12, 0.10, "Caution Advised. Surveillance State."),
}

def get_country_threat(country_code: str) -> dict:
    """
    Returns the threat profile for the given ISO country code.
    Falls back to a default low-risk profile if not in the database.
    """
    code = country_code.upper() if country_code else "XX"
    entry = COUNTRY_THREAT_DB.get(code)
    if entry:
        return {
            "structural_boost": entry[0],
            "situational_boost": entry[1],
            "advisory_label": entry[2],
            "source": "FCDO/StateDept/DFAT Travel Advisory Database",
        }
    # Default: unknown country = moderate baseline
    return {
        "structural_boost": 0.15,
        "situational_boost": 0.10,
        "advisory_label": "No specific travel advisory. Standard precautions.",
        "source": "Default Baseline",
    }
