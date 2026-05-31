"""Population Density Subsystem - Independent urban subsystem.

P_score(t) = 1 - |(Pop_current / Area) - Density_optimal| / Density_max

Where:
- Pop_current: Current population
- Area: Urban area
- Density_optimal: Optimal population density
- Density_max: Maximum density threshold
"""

import numpy as np
from typing import Optional


class PopulationSubsystem:
    """
    Population Density Subsystem.
    
    Measures population distribution relative to optimal density.
    Higher score indicates optimal density distribution.
    """
    
    def __init__(self, optimal_density: float = 5000.0, max_density: float = 20000.0, area: float = 100.0):
        self.optimal_density = optimal_density
        self.max_density = max_density
        self.area = area
    
    def compute(self, population: Optional[float] = None) -> float:
        """
        Compute population density subsystem score.
        
        P_score = 1 - |(Pop/Area) - Density_opt| / Density_max
        """
        if population is None:
            # Simulate population with some randomness
            population = np.random.uniform(200000, 800000)
        
        current_density = population / self.area
        
        # Base physical model
        deviation = abs(current_density - self.optimal_density)
        base_score = 1.0 - (deviation / self.max_density)
        
        # Bound to [0, 1]
        return max(0.0, min(base_score, 1.0))
    
    def get_density_status(self, population: float) -> str:
        """Get density status description."""
        density = population / self.area
        if density < self.optimal_density * 0.8:
            return "UNDER_POPULATED"
        elif density < self.optimal_density * 1.2:
            return "OPTIMAL_DENSITY"
        elif density < self.optimal_density * 1.5:
            return "DENSE"
        else:
            return "OVER_POPULATED"
