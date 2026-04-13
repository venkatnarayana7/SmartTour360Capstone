"""
Responsible Tourism Recommendation Engine — Patent Pillar 5.
Composite score: Safety 40% + Sustainability 25% + Ethics 20% + Pricing 15%.
Produces ranked TourismRecommendation list with XAI rationale per destination.
"""
from dataclasses import dataclass, field


@dataclass
class TourismRecommendation:
    location_id: str
    overall_score: float           # 0.0–1.0
    safety_flag: str               # GREEN | YELLOW | RED
    ethical_score: str             # HIGH | MODERATE | LOW
    sustainability: dict           # eco_score, carbon_delta, sdg_alignment
    pricing: dict                  # fairness_score, hidden_cost_count
    rank: int                      # 1 = best
    rationale: str                 # XAI natural language
    alternatives: list = field(default_factory=list)


class RecommendationEngine:
    WEIGHTS = {
        "safety":        0.40,
        "sustainability": 0.25,
        "ethics":        0.20,
        "pricing":       0.15,
    }
    FLAG_SCORE = {"GREEN": 1.0, "YELLOW": 0.5, "RED": 0.0}
    ETH_SCORE  = {"HIGH": 1.0, "MODERATE": 0.6, "LOW": 0.2}

    def rank(self, candidates: list[dict]) -> list[TourismRecommendation]:
        """
        Score and rank a list of destination dicts.
        Each dict must have: location_id, flag, eco_score,
        ethical_score, price_fairness_score, hidden_cost_count, carbon_delta.
        """
        scored = []
        for c in candidates:
            safety_s = self.FLAG_SCORE.get(c.get("flag", "YELLOW"), 0.5)
            eco_s    = float(c.get("eco_score", 0.5))
            eth_s    = self.ETH_SCORE.get(c.get("ethical_score", "MODERATE"), 0.6)
            price_s  = float(c.get("price_fairness_score", 0.5))

            composite = (
                self.WEIGHTS["safety"]        * safety_s +
                self.WEIGHTS["sustainability"] * eco_s    +
                self.WEIGHTS["ethics"]        * eth_s    +
                self.WEIGHTS["pricing"]       * price_s
            )

            alts = c.get("alternatives", []) if c.get("flag") == "RED" else []

            scored.append(TourismRecommendation(
                location_id=c["location_id"],
                overall_score=round(composite, 4),
                safety_flag=c.get("flag", "YELLOW"),
                ethical_score=c.get("ethical_score", "MODERATE"),
                sustainability={
                    "eco_score": eco_s,
                    "carbon_delta": c.get("carbon_delta", 0),
                },
                pricing={
                    "fairness_score": price_s,
                    "hidden_cost_count": c.get("hidden_cost_count", 0),
                },
                rank=0,
                rationale=self._build_rationale(c, composite),
                alternatives=alts,
            ))

        scored.sort(key=lambda x: x.overall_score, reverse=True)
        for i, rec in enumerate(scored):
            rec.rank = i + 1
        return scored

    def _build_rationale(self, c: dict, score: float) -> str:
        parts = [f"Safety: {c.get('flag', 'UNKNOWN')}"]
        if c.get("eco_score", 0) >= 0.7:
            parts.append("eco-certified destination")
        if c.get("price_fairness_score", 0) >= 0.8:
            parts.append("fair pricing")
        if c.get("hidden_cost_count", 0) > 0:
            parts.append(f"{c['hidden_cost_count']} hidden cost(s) detected")
        if c.get("flag") == "RED":
            parts.append("⚠ travel not recommended")
        return f"Recommended (score {score:.2f}): " + ", ".join(parts) + "."
