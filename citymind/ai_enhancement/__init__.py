"""AI enhancement layer for CITYMIND.

AI is ONLY:
- a predictive improvement tool
- a calibration mechanism for system outputs
- an adaptive weighting and anomaly detection layer

AI is NOT:
- a redefiner of the domain structure
- a unifier of subsystems
- a replacement of the underlying model logic
"""

from citymind.ai_enhancement.weight_optimizer import AIWeightOptimizer
from citymind.ai_enhancement.anomaly_detector import AnomalyDetector

__all__ = ["AIWeightOptimizer", "AnomalyDetector"]
