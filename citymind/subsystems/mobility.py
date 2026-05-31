"""Mobility Behavior Subsystem - Independent urban subsystem.

M_score(t) = (Trips_public + Trips_active) / Total_trips

Where:
- Trips_public: Public transport trips
- Trips_active: Active mobility trips (walking, cycling)
- Total_trips: Total trips
"""

import numpy as np
from typing import Optional


class MobilitySubsystem:
    """
    Mobility Behavior Subsystem.
    
    Measures sustainable mobility efficiency.
    Higher score indicates higher share of sustainable transport.
    """
    
    def __init__(self, public_ratio_target: float = 0.6):
        self.public_ratio_target = public_ratio_target
    
    def compute(
        self,
        public_trips: Optional[float] = None,
        active_trips: Optional[float] = None,
        total_trips: Optional[float] = None
    ) -> float:
        """
        Compute mobility subsystem score.
        
        M_score = (Trips_public + Trips_active) / Total_trips
        """
        if total_trips is None:
            total_trips = np.random.uniform(100000, 500000)
        
        if public_trips is None:
            public_trips = np.random.uniform(30000, 250000)
        
        if active_trips is None:
            active_trips = np.random.uniform(10000, 100000)
        
        # Base physical model
        sustainable_trips = public_trips + active_trips
        score = sustainable_trips / total_trips if total_trips > 0 else 0.0
        
        # Bound to [0, 1]
        return max(0.0, min(score, 1.0))
    
    def get_mobility_status(self, public_trips: float, active_trips: float, total_trips: float) -> str:
        """Get mobility status description."""
        sustainable_ratio = (public_trips + active_trips) / total_trips
        if sustainable_ratio >= self.public_ratio_target:
            return "SUSTAINABLE_MOBILITY"
        elif sustainable_ratio >= 0.4:
            return "MODERATE_SUSTAINABILITY"
        else:
            return "CAR_DEPENDENT"
