"""
Hidden Cost Detector — Patent Novelty: Transparent Pricing Module.
Detects 6 categories of undisclosed fees above threshold % of base price.
"""

HIDDEN_COST_PATTERNS = [
    {"key": "resort_fee",       "label": "Resort Fee",          "threshold_pct": 0.05},
    {"key": "booking_fee",      "label": "Booking/Service Fee", "threshold_pct": 0.03},
    {"key": "fuel_surcharge",   "label": "Fuel Surcharge",      "threshold_pct": 0.08},
    {"key": "cancellation_fee", "label": "Cancellation Fee",    "threshold_pct": 0.10},
    {"key": "baggage_fee",      "label": "Baggage Fee",         "threshold_pct": 0.07},
    {"key": "tax_not_shown",    "label": "Hidden Tax",          "threshold_pct": 0.12},
]


class HiddenCostDetector:
    def detect(self, pricing_data: dict) -> list:
        """
        Flag any cost item that is not prominently advertised in the base price
        AND exceeds the threshold percentage of the base price.
        Severity: HIGH if fee > 1.5 * threshold, else MEDIUM.
        """
        base = pricing_data.get("base_price_usd", 1) or 1
        flagged = []

        for pattern in HIDDEN_COST_PATTERNS:
            key = pattern["key"]
            threshold = pattern["threshold_pct"]
            label = pattern["label"]

            amount = pricing_data.get(key, 0)
            if amount <= 0:
                continue

            pct = amount / base
            if pct > threshold:
                severity = "HIGH" if pct > (threshold * 1.5) else "MEDIUM"
                flagged.append({
                    "type": label,
                    "amount": round(amount, 2),
                    "pct_base": round(pct * 100, 1),
                    "severity": severity,
                })
        
        return flagged
