"""Transport Flow Subsystem - Independent urban subsystem.

T_score(t) = [1 - (V_demand / C_capacity)] + ε_T(t)

Where:
- V_demand: Traffic volume demand
- C_capacity: Road network capacity
- ε_T(t): AI-assisted prediction correction term
"""

import numpy as np
from typing import Optional


class TransportSubsystem:
    """
    Transport Flow Subsystem.
    
    Measures traffic congestion and flow efficiency.
    Higher score indicates better traffic flow.
    """
    
    def __init__(self, capacity: float = 10000.0):
        self.capacity = capacity
        self.ai_correction = 0.0
    
    def compute(self, demand: Optional[float] = None, use_ai: bool = True) -> float:
        """
        Compute transport subsystem score.
        
        T_score = [1 - (V_demand / C_capacity)] + ε_T(t)
        """
        if demand is None:
            # Simulate demand with some randomness
            demand = np.random.uniform(2000, 9000)
        
        # Base physical model
        if demand >= self.capacity:
            base_score = 0.0
        else:
            base_score = 1.0 - (demand / self.capacity)
        
        # AI-assisted correction (bounded)
        if use_ai:
            self.ai_correction = self._ai_prediction(demand)
        else:
            self.ai_correction = 0.0
        
        score = base_score + self.ai_correction
        
        # Bound to [0, 1]
        return max(0.0, min(score, 1.0))
    
    def _ai_prediction(self, demand: float) -> float:
        """AI-assisted prediction correction term ε_T(t)."""
        # Simple ML-inspired correction based on demand patterns
        # Bound to ±0.05 (5% max correction)
        correction = -0.02 * (demand / self.capacity - 0.5)
        return max(-0.05, min(correction, 0.05))
    
    def get_congestion_level(self, demand: float) -> str:
        """Get congestion level description."""
        ratio = demand / self.capacity
        if ratio < 0.5:
            return "LIGHT_TRAFFIC"
        elif ratio < 0.75:
            return "MODERATE_CONGESTION"
        elif ratio < 0.90:
            return "HEAVY_CONGESTION"
        else:
            return "GRIDLOCK"
