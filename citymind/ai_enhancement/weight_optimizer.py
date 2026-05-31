"""AI-enhanced weight optimization for Urban Health Index.

AI strictly bounded to optimization of weights (Σ w_i = 1.0)
Does NOT modify subsystem models or merge them.
"""

import numpy as np
from typing import Dict, Optional


class AIWeightOptimizer:
    """
    AI weight optimizer for UHI aggregation.
    
    Adjusts weights based on historical performance and anomaly detection.
    Maintains constraint: Σ w_i = 1.0
    """
    
    def __init__(self, learning_rate: float = 0.01):
        self.learning_rate = learning_rate
        self.historical_scores = []
        self.current_weights = {
            "transport": 0.20,
            "population": 0.20,
            "energy": 0.20,
            "mobility": 0.20,
            "infrastructure": 0.20
        }
    
    def optimize_weights(self, scores: Dict[str, float]) -> Dict[str, float]:
        """
        Optimize subsystem weights based on recent performance.
        
        Higher performing subsystems receive higher weights.
        Constraint: Σ w_i = 1.0
        """
        self.historical_scores.append(scores)
        
        # Calculate performance-based weights
        total_performance = sum(scores.values())
        if total_performance > 0:
            raw_weights = {k: v / total_performance for k, v in scores.items()}
        else:
            raw_weights = self.current_weights.copy()
        
        # Apply learning rate for smooth transition
        for k in self.current_weights:
            self.current_weights[k] = (1 - self.learning_rate) * self.current_weights[k] + \
                                       self.learning_rate * raw_weights[k]
        
        # Ensure sum to 1.0
        total = sum(self.current_weights.values())
        if total > 0:
            self.current_weights = {k: v / total for k, v in self.current_weights.items()}
        
        return self.current_weights.copy()
    
    def detect_anomaly(self, scores: Dict[str, float], threshold: float = 0.3) -> bool:
        """Detect anomalies in subsystem scores."""
        if len(self.historical_scores) < 5:
            return False
        
        recent_scores = self.historical_scores[-5:]
        mean_scores = {}
        std_scores = {}
        
        for subsystem in scores.keys():
            values = [s[subsystem] for s in recent_scores]
            mean_scores[subsystem] = np.mean(values)
            std_scores[subsystem] = np.std(values)
        
        for subsystem in scores.keys():
            deviation = abs(scores[subsystem] - mean_scores[subsystem])
            if std_scores[subsystem] > 0 and deviation / std_scores[subsystem] > threshold:
                return True
        
        return False
    
    def forecast_uhi(self, scores: Dict[str, float], horizon_hours: int = 48) -> float:
        """Forecast future UHI using simple trend extrapolation."""
        if len(self.historical_scores) < 10:
            return sum(scores.values()) / len(scores)
        
        # Simple linear trend
        recent_uhi = [sum(s.values()) / len(s) for s in self.historical_scores[-10:]]
        trend = (recent_uhi[-1] - recent_uhi[0]) / len(recent_uhi)
        
        forecast = recent_uhi[-1] + trend * (horizon_hours / 24)
        
        return max(0.0, min(forecast, 1.0))
