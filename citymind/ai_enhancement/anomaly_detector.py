"""Anomaly detection for urban subsystems.

AI-assisted anomaly detection for identifying stressed subsystems.
"""

import numpy as np
from typing import Dict, List, Optional


class AnomalyDetector:
    """
    Anomaly detection for urban subsystems.
    
    Identifies which subsystem is experiencing stress.
    Does NOT modify subsystem models.
    """
    
    def __init__(self, threshold: float = 2.0):
        self.threshold = threshold
        self.history: List[Dict[str, float]] = []
    
    def detect(self, scores: Dict[str, float]) -> Dict[str, any]:
        """
        Detect anomalies in subsystem scores.
        
        Returns:
            Dictionary with detection results
        """
        self.history.append(scores)
        
        if len(self.history) < 3:
            return {"anomaly_detected": False, "affected_subsystems": []}
        
        anomalies = []
        
        for subsystem, score in scores.items():
            recent_scores = [h[subsystem] for h in self.history[-5:] if subsystem in h]
            
            if len(recent_scores) >= 3:
                mean = np.mean(recent_scores)
                std = np.std(recent_scores)
                
                if std > 0:
                    z_score = abs(score - mean) / std
                    if z_score > self.threshold:
                        anomalies.append({
                            "subsystem": subsystem,
                            "score": score,
                            "deviation": z_score,
                            "severity": "HIGH" if z_score > 3 else "MEDIUM"
                        })
        
        return {
            "anomaly_detected": len(anomalies) > 0,
            "affected_subsystems": anomalies,
            "threshold": self.threshold
        }
    
    def get_stressed_subsystem(self, scores: Dict[str, float]) -> Optional[str]:
        """Identify the most stressed subsystem."""
        result = self.detect(scores)
        
        if not result["anomaly_detected"]:
            return None
        
        anomalies = result["affected_subsystems"]
        if not anomalies:
            return None
        
        # Return subsystem with highest deviation
        return max(anomalies, key=lambda x: x["deviation"])["subsystem"]
