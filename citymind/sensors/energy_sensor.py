"""Energy consumption sensor data processor."""

import numpy as np
from typing import Dict


class EnergySensor:
    """Energy grid sensor data processor."""
    
    def __init__(self):
        pass
    
    def process(self, demand: float, supply: float) -> Dict:
        """Process energy data."""
        return {
            "demand": demand,
            "supply": supply,
            "deficit_ratio": max(0, (demand - supply) / supply) if supply > 0 else 1.0,
            "score": (supply - demand) / supply if supply > demand else 0.0
        }
    
    def detect_deficit(self, demand: float, supply: float) -> bool:
        """Detect energy deficit."""
        return demand > supply * 0.95
