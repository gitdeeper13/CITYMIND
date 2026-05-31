"""Tests for Urban Health Index."""

import pytest
import sys
sys.path.insert(0, '.')

from citymind.uhi import UrbanHealthIndex, UrbanSignal


class TestUHI:
    """Tests for Urban Health Index."""
    
    def test_optimized_flow(self):
        uhi = UrbanHealthIndex()
        result = uhi.compute(0.95, 0.95, 0.95, 0.95, 0.95)
        assert result.uhi >= 0.85
        assert result.signal == UrbanSignal.OPTIMIZED_FLOW
    
    def test_stressed_warning(self):
        uhi = UrbanHealthIndex()
        result = uhi.compute(0.80, 0.80, 0.80, 0.80, 0.80)
        assert 0.70 <= result.uhi < 0.85
        assert result.signal == UrbanSignal.STRESSED_WARNING
    
    def test_mitigation_phase(self):
        uhi = UrbanHealthIndex()
        result = uhi.compute(0.60, 0.60, 0.60, 0.60, 0.60)
        assert 0.55 <= result.uhi < 0.70
        assert result.signal == UrbanSignal.SYSTEMIC_MITIGATION
    
    def test_critical_breach(self):
        uhi = UrbanHealthIndex()
        result = uhi.compute(0.40, 0.40, 0.40, 0.40, 0.40)
        assert result.uhi < 0.55
        assert result.signal == UrbanSignal.CRITICAL_BREACH
    
    def test_weight_sum_constraint(self):
        uhi = UrbanHealthIndex()
        weights = {"transport": 0.3, "population": 0.3, "energy": 0.2, "mobility": 0.1, "infrastructure": 0.1}
        result = uhi.compute(0.9, 0.8, 0.7, 0.6, 0.5, weights=weights)
        total = sum(result.weights.values())
        assert abs(total - 1.0) < 0.01


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
