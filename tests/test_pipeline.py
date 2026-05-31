"""Integration tests for CITYMIND pipeline."""

import pytest
import sys
sys.path.insert(0, '.')

from citymind.pipeline import CityMindAssessor


class TestPipeline:
    """Tests for CITYMIND pipeline."""
    
    def test_evaluate_returns_result(self):
        assessor = CityMindAssessor()
        result = assessor.evaluate()
        
        assert hasattr(result, 'uhi_result')
        assert hasattr(result, 'subsystem_scores')
        assert hasattr(result, 'ai_weights')
        assert hasattr(result, 'anomaly_detected')
    
    def test_uhi_in_bounds(self):
        assessor = CityMindAssessor()
        result = assessor.evaluate()
        assert 0.0 <= result.uhi_result.uhi <= 1.0
    
    def test_signal_is_valid(self):
        assessor = CityMindAssessor()
        result = assessor.evaluate()
        valid_signals = [
            "🟢 OPTIMIZED_URBAN_FLOW",
            "🟠 STRESSED_SUBSYSTEM_WARNING",
            "🟠 SYSTEMIC_MITIGATION_PHASE",
            "🔴 CRITICAL_INFRASTRUCTURE_BREACH"
        ]
        assert result.uhi_result.signal.value in valid_signals
    
    def test_weights_sum_to_one(self):
        assessor = CityMindAssessor(ai_enhancement=True)
        result = assessor.evaluate()
        total = sum(result.ai_weights.values())
        assert abs(total - 1.0) < 0.01
    
    def test_ai_enhancement_toggle(self):
        assessor_on = CityMindAssessor(ai_enhancement=True)
        assessor_off = CityMindAssessor(ai_enhancement=False)
        
        result_on = assessor_on.evaluate()
        result_off = assessor_off.evaluate()
        
        assert result_on.ai_weights != result_off.ai_weights


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
