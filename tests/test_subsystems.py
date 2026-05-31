"""Unit tests for CITYMIND subsystems."""

import pytest
import sys
sys.path.insert(0, '.')

from citymind.subsystems.transport import TransportSubsystem
from citymind.subsystems.population import PopulationSubsystem
from citymind.subsystems.energy import EnergySubsystem
from citymind.subsystems.mobility import MobilitySubsystem
from citymind.subsystems.infrastructure import InfrastructureSubsystem


class TestTransportSubsystem:
    """Tests for Transport Flow Subsystem."""
    
    def test_light_traffic(self):
        transport = TransportSubsystem(capacity=10000)
        score = transport.compute(demand=2000)
        assert score > 0.7
    
    def test_heavy_traffic(self):
        transport = TransportSubsystem(capacity=10000)
        score = transport.compute(demand=9500)
        assert score < 0.1
    
    def test_congestion_level(self):
        transport = TransportSubsystem(capacity=10000)
        level = transport.get_congestion_level(8000)
        assert level in ["MODERATE_CONGESTION", "HEAVY_CONGESTION"]


class TestPopulationSubsystem:
    """Tests for Population Density Subsystem."""
    
    def test_optimal_density(self):
        pop = PopulationSubsystem(optimal_density=5000, max_density=20000, area=100)
        score = pop.compute(population=500000)
        assert score >= 0.9
    
    def test_overpopulated(self):
        pop = PopulationSubsystem(optimal_density=5000, max_density=20000, area=100)
        score = pop.compute(population=1500000)
        assert 0.4 <= score <= 0.6


class TestEnergySubsystem:
    """Tests for Energy Consumption Subsystem."""
    
    def test_surplus(self):
        energy = EnergySubsystem(supply_grid=1000)
        score = energy.compute(demand=400)
        assert score > 0.5
    
    def test_deficit(self):
        energy = EnergySubsystem(supply_grid=1000)
        score = energy.compute(demand=950)
        assert score < 0.1


class TestMobilitySubsystem:
    """Tests for Mobility Behavior Subsystem."""
    
    def test_sustainable(self):
        mobility = MobilitySubsystem()
        score = mobility.compute(public_trips=300000, active_trips=100000, total_trips=500000)
        assert score > 0.7
    
    def test_car_dependent(self):
        mobility = MobilitySubsystem()
        score = mobility.compute(public_trips=50000, active_trips=20000, total_trips=500000)
        assert score < 0.2


class TestInfrastructureSubsystem:
    """Tests for Infrastructure Load Subsystem."""
    
    def test_normal_load(self):
        infra = InfrastructureSubsystem(critical_limit=0.8)
        score = infra.compute(load=0.4)
        assert 0.45 <= score <= 0.55
    
    def test_overload(self):
        infra = InfrastructureSubsystem(critical_limit=0.8)
        score = infra.compute(load=0.9)
        assert score == 0.0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
