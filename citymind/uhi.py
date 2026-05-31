"""Urban Health Index (UHI) composite metric."""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional


class UrbanSignal(Enum):
    """Four-level governance signals."""
    OPTIMIZED_FLOW = "🟢 OPTIMIZED_URBAN_FLOW"
    STRESSED_WARNING = "🟠 STRESSED_SUBSYSTEM_WARNING"
    SYSTEMIC_MITIGATION = "🟠 SYSTEMIC_MITIGATION_PHASE"
    CRITICAL_BREACH = "🔴 CRITICAL_INFRASTRUCTURE_BREACH"


@dataclass
class UHIResult:
    """UHI assessment result container."""
    uhi: float
    signal: UrbanSignal
    transport_score: float
    population_score: float
    energy_score: float
    mobility_score: float
    infrastructure_score: float
    weights: Dict[str, float]


class UrbanHealthIndex:
    """
    Urban Health Index (UHI) composite metric.
    
    UHI(t) = w_T·T_score + w_P·P_score + w_E·E_score + w_M·M_score + w_I·I_score
    Constraint: Σ w_i = 1.0 (AI-enhanced weight optimization)
    
    Governance thresholds:
    - UHI ≥ 0.85: 🟢 Optimized Urban Flow
    - 0.70 ≤ UHI < 0.85: 🟠 Stressed Subsystem Warning
    - 0.55 ≤ UHI < 0.70: 🟠 Systemic Mitigation Phase
    - UHI < 0.55: 🔴 Critical Infrastructure Breach
    """
    
    # Governance thresholds
    OPTIMIZED_THRESHOLD = 0.85
    STRESSED_THRESHOLD = 0.70
    MITIGATION_THRESHOLD = 0.55
    
    # Default weights (can be optimized by AI)
    DEFAULT_WEIGHTS = {
        "transport": 0.20,
        "population": 0.20,
        "energy": 0.20,
        "mobility": 0.20,
        "infrastructure": 0.20
    }
    
    def __init__(self, ai_weight_optimization: bool = True):
        self.ai_weight_optimization = ai_weight_optimization
    
    def compute(
        self,
        transport_score: float,
        population_score: float,
        energy_score: float,
        mobility_score: float,
        infrastructure_score: float,
        weights: Optional[Dict[str, float]] = None
    ) -> UHIResult:
        """
        Compute Urban Health Index.
        
        Args:
            transport_score: T_score ∈ [0, 1]
            population_score: P_score ∈ [0, 1]
            energy_score: E_score ∈ [0, 1]
            mobility_score: M_score ∈ [0, 1]
            infrastructure_score: I_score ∈ [0, 1]
            weights: Optional custom weights (defaults to equal weights)
        
        Returns:
            UHIResult with composite score and governance signal
        """
        if weights is None:
            weights = self.DEFAULT_WEIGHTS.copy()
        
        # Normalize weights to sum to 1.0
        total = sum(weights.values())
        if total > 0:
            weights = {k: v / total for k, v in weights.items()}
        
        # Compute weighted sum
        uhi = (
            weights.get("transport", 0.20) * transport_score +
            weights.get("population", 0.20) * population_score +
            weights.get("energy", 0.20) * energy_score +
            weights.get("mobility", 0.20) * mobility_score +
            weights.get("infrastructure", 0.20) * infrastructure_score
        )
        
        # Bound UHI to [0, 1]
        uhi = max(0.0, min(uhi, 1.0))
        
        # Determine governance signal
        if uhi >= self.OPTIMIZED_THRESHOLD:
            signal = UrbanSignal.OPTIMIZED_FLOW
        elif uhi >= self.STRESSED_THRESHOLD:
            signal = UrbanSignal.STRESSED_WARNING
        elif uhi >= self.MITIGATION_THRESHOLD:
            signal = UrbanSignal.SYSTEMIC_MITIGATION
        else:
            signal = UrbanSignal.CRITICAL_BREACH
        
        return UHIResult(
            uhi=uhi,
            signal=signal,
            transport_score=transport_score,
            population_score=population_score,
            energy_score=energy_score,
            mobility_score=mobility_score,
            infrastructure_score=infrastructure_score,
            weights=weights
        )
    
    def get_governance_action(self, signal: UrbanSignal) -> str:
        """Get governance action based on UHI signal."""
        actions = {
            UrbanSignal.OPTIMIZED_FLOW: "Continue digital monitoring; update prediction database",
            UrbanSignal.STRESSED_WARNING: "Activate anomaly detection; isolate affected subsystem",
            UrbanSignal.SYSTEMIC_MITIGATION: "Apply immediate balancing measures; reroute paths; rationalize loads",
            UrbanSignal.CRITICAL_BREACH: "Declare operational state of emergency; direct load reset intervention"
        }
        return actions.get(signal, "Unknown signal")
