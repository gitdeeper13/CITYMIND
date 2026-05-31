"""Infrastructure Load Subsystem - Independent urban subsystem.

I_score(t) = 1 - (Load_infrastructure / Load_critical_limit)

Where:
- Load_infrastructure: Current infrastructure load
- Load_critical_limit: Critical load limit
"""

import numpy as np
from typing import Optional


class InfrastructureSubsystem:
    """
    Infrastructure Load Subsystem.
    
    Measures utility and infrastructure pressure.
    Higher score indicates lower infrastructure stress.
    """
    
    def __init__(self, critical_limit: float = 0.8):
        self.critical_limit = critical_limit
    
    def compute(self, load: Optional[float] = None) -> float:
        """
        Compute infrastructure subsystem score.
        
        I_score = 1 - (Load_infrastructure / Load_critical_limit)
        """
        if load is None:
            # Simulate load with some randomness
            load = np.random.uniform(0.2, 0.9)
        
        # Base physical model
        if load >= self.critical_limit:
            score = 0.0
        else:
            score = 1.0 - (load / self.critical_limit)
        
        # Bound to [0, 1]
        return max(0.0, min(score, 1.0))
    
    def get_infrastructure_status(self, load: float) -> str:
        """Get infrastructure status description."""
        if load < 0.4:
            return "LOW_UTILIZATION"
        elif load < 0.6:
            return "NORMAL_OPERATION"
        elif load < self.critical_limit:
            return "ELEVATED_STRESS"
        else:
            return "OVERLOAD_CRITICAL"
