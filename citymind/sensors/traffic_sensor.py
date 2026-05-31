"""Traffic sensor data processor."""

import numpy as np
from typing import Dict, Optional


class TrafficSensor:
    """Traffic flow sensor data processor."""
    
    def __init__(self, sampling_rate: float = 60.0):
        self.sampling_rate = sampling_rate
    
    def process(self, raw_data: np.ndarray) -> Dict:
        """Process raw traffic sensor data."""
        return {
            "volume": float(np.mean(raw_data)),
            "peak": float(np.max(raw_data)),
            "congestion_ratio": float(np.mean(raw_data) / 10000),
            "timestamp": None
        }
    
    def detect_congestion(self, volume: float, capacity: float = 10000) -> bool:
        """Detect traffic congestion."""
        return volume / capacity > 0.85
