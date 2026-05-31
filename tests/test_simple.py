"""Simple tests for CITYMIND."""

import sys
sys.path.insert(0, '.')


def test_uhi_formula():
    """Test Urban Health Index formula."""
    print("\n=== Testing UHI Formula ===")
    
    def compute_uhi(t, p, e, m, i, w_t=0.2, w_p=0.2, w_e=0.2, w_m=0.2, w_i=0.2):
        return w_t*t + w_p*p + w_e*e + w_m*m + w_i*i
    
    # Perfect city
    uhi = compute_uhi(1.0, 1.0, 1.0, 1.0, 1.0)
    print(f"  Perfect UHI: {uhi:.3f}")
    assert uhi == 1.0
    
    # Stressed city
    uhi = compute_uhi(0.5, 0.6, 0.7, 0.8, 0.6)
    print(f"  Stressed UHI: {uhi:.3f}")
    assert 0.60 <= uhi <= 0.70
    
    print("✓ UHI test passed!")


def test_transport_subsystem():
    """Test Transport subsystem."""
    print("\n=== Testing Transport Subsystem ===")
    
    from citymind.subsystems.transport import TransportSubsystem
    
    transport = TransportSubsystem(capacity=10000)
    
    # Light traffic
    score = transport.compute(demand=2000)
    print(f"  Light traffic score: {score:.3f}")
    assert score > 0.7
    
    # Heavy traffic
    score = transport.compute(demand=9500)
    print(f"  Heavy traffic score: {score:.3f}")
    assert score < 0.1
    
    print("✓ Transport test passed!")


def test_population_subsystem():
    """Test Population Density subsystem."""
    print("\n=== Testing Population Subsystem ===")
    
    from citymind.subsystems.population import PopulationSubsystem
    
    population = PopulationSubsystem(optimal_density=5000, max_density=20000, area=100)
    
    # Optimal density (500,000 / 100 = 5000)
    score = population.compute(population=500000)
    print(f"  Optimal density score: {score:.3f}")
    assert score >= 0.9
    
    # Overpopulated (1,500,000 / 100 = 15000, deviation = 10000, max=20000)
    score = population.compute(population=1500000)
    print(f"  Overpopulated score: {score:.3f}")
    assert 0.4 <= score <= 0.6
    
    print("✓ Population test passed!")


def test_energy_subsystem():
    """Test Energy subsystem."""
    print("\n=== Testing Energy Subsystem ===")
    
    from citymind.subsystems.energy import EnergySubsystem
    
    energy = EnergySubsystem(supply_grid=1000)
    
    # Surplus
    score = energy.compute(demand=400)
    print(f"  Surplus score: {score:.3f}")
    assert score > 0.5
    
    # Deficit
    score = energy.compute(demand=950)
    print(f"  Deficit score: {score:.3f}")
    assert score < 0.1
    
    print("✓ Energy test passed!")


def test_mobility_subsystem():
    """Test Mobility subsystem."""
    print("\n=== Testing Mobility Subsystem ===")
    
    from citymind.subsystems.mobility import MobilitySubsystem
    
    mobility = MobilitySubsystem()
    
    # Sustainable
    score = mobility.compute(public_trips=300000, active_trips=100000, total_trips=500000)
    print(f"  Sustainable score: {score:.3f}")
    assert score > 0.7
    
    # Car-dependent
    score = mobility.compute(public_trips=50000, active_trips=20000, total_trips=500000)
    print(f"  Car-dependent score: {score:.3f}")
    assert score < 0.2
    
    print("✓ Mobility test passed!")


def test_infrastructure_subsystem():
    """Test Infrastructure subsystem."""
    print("\n=== Testing Infrastructure Subsystem ===")
    
    from citymind.subsystems.infrastructure import InfrastructureSubsystem
    
    infra = InfrastructureSubsystem(critical_limit=0.8)
    
    # Normal load (0.4/0.8 = 0.5, 1-0.5 = 0.5)
    score = infra.compute(load=0.4)
    print(f"  Normal load score: {score:.3f}")
    assert 0.45 <= score <= 0.55
    
    # Overload (0.9 >= 0.8, score = 0)
    score = infra.compute(load=0.9)
    print(f"  Overload score: {score:.3f}")
    assert score == 0.0
    
    print("✓ Infrastructure test passed!")


def test_pipeline():
    """Test full CITYMIND pipeline."""
    print("\n=== Testing CITYMIND Pipeline ===")
    
    from citymind.pipeline import CityMindAssessor
    
    assessor = CityMindAssessor()
    result = assessor.evaluate()
    
    print(f"  UHI: {result.uhi_result.uhi:.3f}")
    print(f"  Signal: {result.uhi_result.signal.value}")
    print(f"  Anomaly detected: {result.anomaly_detected}")
    
    assert 0.0 <= result.uhi_result.uhi <= 1.0
    print("✓ Pipeline test passed!")


def test_governance_signals():
    """Test governance signal classification."""
    print("\n=== Testing Governance Signals ===")
    
    from citymind.uhi import UrbanHealthIndex, UrbanSignal
    
    uhi = UrbanHealthIndex()
    
    # Test each threshold level
    signals = [
        (0.95, UrbanSignal.OPTIMIZED_FLOW),
        (0.80, UrbanSignal.STRESSED_WARNING),
        (0.60, UrbanSignal.SYSTEMIC_MITIGATION),
        (0.40, UrbanSignal.CRITICAL_BREACH),
    ]
    
    for value, expected in signals:
        result = uhi.compute(value, value, value, value, value)
        print(f"  UHI={value:.2f}: {result.signal.value}")
        assert result.signal == expected
    
    print("✓ Governance signals test passed!")


def test_ai_weight_optimization():
    """Test AI weight optimization."""
    print("\n=== Testing AI Weight Optimization ===")
    
    from citymind.ai_enhancement.weight_optimizer import AIWeightOptimizer
    
    optimizer = AIWeightOptimizer()
    
    scores = {
        "transport": 0.9,
        "population": 0.8,
        "energy": 0.7,
        "mobility": 0.6,
        "infrastructure": 0.5
    }
    
    weights = optimizer.optimize_weights(scores)
    total = sum(weights.values())
    
    print(f"  Optimized weights: {weights}")
    print(f"  Sum of weights: {total:.3f}")
    
    assert abs(total - 1.0) < 0.01
    print("✓ AI weight optimization test passed!")


def run_all():
    print("=" * 50)
    print("CITYMIND TEST SUITE")
    print("=" * 50)
    
    tests = [
        test_uhi_formula,
        test_transport_subsystem,
        test_population_subsystem,
        test_energy_subsystem,
        test_mobility_subsystem,
        test_infrastructure_subsystem,
        test_pipeline,
        test_governance_signals,
        test_ai_weight_optimization,
    ]
    
    passed = 0
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} failed: Assertion error")
        except Exception as e:
            print(f"✗ {test.__name__} failed: {e}")
    
    print("\n" + "=" * 50)
    print(f"RESULTS: {passed}/{len(tests)} passed")
    print("=" * 50)


if __name__ == "__main__":
    run_all()
