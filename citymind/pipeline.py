"""CITYMIND main assessment pipeline."""

from dataclasses import dataclass
from typing import Dict, Optional

import numpy as np

from citymind.uhi import UrbanHealthIndex, UHIResult, UrbanSignal
from citymind.subsystems.transport import TransportSubsystem
from citymind.subsystems.population import PopulationSubsystem
from citymind.subsystems.energy import EnergySubsystem
from citymind.subsystems.mobility import MobilitySubsystem
from citymind.subsystems.infrastructure import InfrastructureSubsystem
from citymind.ai_enhancement.weight_optimizer import AIWeightOptimizer


@dataclass
class PipelineResult:
    """Complete pipeline assessment result."""
    uhi_result: UHIResult
    subsystem_scores: Dict[str, float]
    ai_weights: Dict[str, float]
    anomaly_detected: bool
    forecast_uhi: Optional[float]


class CityMindAssessor:
    """
    CITYMIND main assessment pipeline.
    
    Integrates five independent urban subsystems with AI enhancement
    strictly bounded to optimization and anomaly detection.
    """
    
    def __init__(
        self,
        config: Optional[Dict] = None,
        ai_enhancement: bool = True
    ):
        self.config = config or {}
        self.ai_enhancement = ai_enhancement
        
        # Initialize five independent subsystems
        self.transport = TransportSubsystem()
        self.population = PopulationSubsystem()
        self.energy = EnergySubsystem()
        self.mobility = MobilitySubsystem()
        self.infrastructure = InfrastructureSubsystem()
        
        # Initialize AI enhancement layer
        self.ai_weight_optimizer = AIWeightOptimizer() if ai_enhancement else None
        self.uhi = UrbanHealthIndex(ai_weight_optimization=ai_enhancement)
    
    def evaluate(self) -> PipelineResult:
        """
        Run full CITYMIND assessment pipeline.
        
        Each subsystem is evaluated independently. AI only enhances
        weight optimization and anomaly detection.
        """
        # Evaluate each subsystem independently
        transport_score = self.transport.compute()
        population_score = self.population.compute()
        energy_score = self.energy.compute()
        mobility_score = self.mobility.compute()
        infrastructure_score = self.infrastructure.compute()
        
        subsystem_scores = {
            "transport": transport_score,
            "population": population_score,
            "energy": energy_score,
            "mobility": mobility_score,
            "infrastructure": infrastructure_score
        }
        
        # AI-enhanced weight optimization
        if self.ai_enhancement and self.ai_weight_optimizer:
            weights = self.ai_weight_optimizer.optimize_weights(subsystem_scores)
            anomaly_detected = self.ai_weight_optimizer.detect_anomaly(subsystem_scores)
            forecast_uhi = self.ai_weight_optimizer.forecast_uhi(subsystem_scores)
        else:
            weights = None
            anomaly_detected = False
            forecast_uhi = None
        
        # Compute UHI composite index
        uhi_result = self.uhi.compute(
            transport_score=transport_score,
            population_score=population_score,
            energy_score=energy_score,
            mobility_score=mobility_score,
            infrastructure_score=infrastructure_score,
            weights=weights
        )
        
        return PipelineResult(
            uhi_result=uhi_result,
            subsystem_scores=subsystem_scores,
            ai_weights=weights or self.uhi.DEFAULT_WEIGHTS,
            anomaly_detected=anomaly_detected,
            forecast_uhi=forecast_uhi
        )
    
    def get_urban_signal(self) -> UrbanSignal:
        """Get current urban governance signal."""
        result = self.evaluate()
        return result.uhi_result.signal
