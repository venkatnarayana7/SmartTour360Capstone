"""
Unit Tests — Sustainability Scorer
"""
import pytest
from app.services.sustainability_scorer import (
    haversine_km,
    calculate_carbon_footprint,
    sustainability_index,
)


class TestSustainabilityScorer:

    def test_haversine_distance_known_cities(self):
        # London (51.5, -0.12) to Paris (48.85, 2.35) ≈ 341 km
        dist = haversine_km(51.5, -0.12, 48.85, 2.35)
        assert 330 < dist < 355

    def test_flight_higher_carbon_than_train(self):
        route = {"origin_lat": 51.5, "origin_lon": -0.12, "dest_lat": 48.85, "dest_lon": 2.35}
        flight = calculate_carbon_footprint({**route, "transport_mode": "flight"})
        train  = calculate_carbon_footprint({**route, "transport_mode": "train"})
        assert flight > train

    def test_eco_hotel_reduces_footprint(self):
        route = {"origin_lat": 51.5, "origin_lon": -0.12, "dest_lat": 48.85, "dest_lon": 2.35, "transport_mode": "flight"}
        normal = calculate_carbon_footprint({**route, "eco_certified_hotel": False})
        eco    = calculate_carbon_footprint({**route, "eco_certified_hotel": True})
        assert eco < normal

    def test_sustainability_index_positive_when_greener(self):
        si = sustainability_index(baseline_kg=100.0, recommended_kg=70.0)
        assert si == 30.0

    def test_sustainability_index_zero_on_same(self):
        si = sustainability_index(baseline_kg=100.0, recommended_kg=100.0)
        assert si == 0.0

    def test_sustainability_index_negative_when_worse(self):
        si = sustainability_index(baseline_kg=100.0, recommended_kg=130.0)
        assert si < 0
