"""Energy Consumption Subsystem - Independent urban subsystem.

E_score(t) = (Supply_grid - Demand_urban) / Supply_grid

Where:
- Supply_grid: Energy supply from grid
- Demand_urban: Urban energy demand
"""

import numpy as np
from typing import Optional


class EnergySubsystem:
    """
    Energy Consumption Subsystem.
    
    Measures energy surplus or deficit.
    Higher score indicates sufficient energy supply.
    """
    
    def __init__(self, supply_grid: float = 1000.0):
        self.supply_grid = supply_grid
    
    def compute(self, demand: Optional[float] = None) -> float:
        """
        Compute energy subsystem score.
        
        E_score = (Supply_grid - Demand_urban) / Supply_grid
        """
        if demand is None:
            # Simulate demand with some randomness
            demand = np.random.uniform(300, 900)
        
        # Base physical model
        if demand >= self.supply_grid:
            score = 0.0
        else:
            score = (self.supply_grid - demand) / self.supply_grid
        
        # Bound to [0, 1]
        return max(0.0, min(score, 1.0))
    
    def get_energy_status(self, demand: float) -> str:
        """Get energy status description."""
        ratio = demand / self.supply_grid
        if ratio < 0.5:
            return "SURPLUS_ENERGY"
        elif ratio < 0.8:
            return "BALANCED"
        elif ratio < 0.95:
            return "HIGH_DEMAND"
        else:
            return "ENERGY_DEFICIT"
