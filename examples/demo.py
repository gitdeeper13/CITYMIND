"""Demo script for CITYMIND."""

from citymind import CityMindAssessor
from citymind.subsystems import TransportSubsystem, EnergySubsystem


def demo_transport():
    print("\n=== Transport Subsystem Demo ===")
    transport = TransportSubsystem(capacity=10000)
    
    for demand in [2000, 5000, 8000, 9500]:
        score = transport.compute(demand=demand)
        level = transport.get_congestion_level(demand)
        print(f"  Demand: {demand:4d} → Score: {score:.3f} ({level})")


def demo_energy():
    print("\n=== Energy Subsystem Demo ===")
    energy = EnergySubsystem(supply_grid=1000)
    
    for demand in [300, 600, 850, 950]:
        score = energy.compute(demand=demand)
        status = energy.get_energy_status(demand)
        print(f"  Demand: {demand:3d} → Score: {score:.3f} ({status})")


def demo_uhi():
    print("\n=== Urban Health Index Demo ===")
    assessor = CityMindAssessor()
    result = assessor.evaluate()
    
    print(f"  UHI: {result.uhi_result.uhi:.3f}")
    print(f"  Signal: {result.uhi_result.signal.value}")
    print(f"  Subsystem scores: {result.subsystem_scores}")
    print(f"  AI weights: {result.ai_weights}")
    print(f"  Anomaly detected: {result.anomaly_detected}")


if __name__ == "__main__":
    print("=" * 50)
    print("CITYMIND Demo")
    print("=" * 50)
    
    demo_transport()
    demo_energy()
    demo_uhi()
    
    print("\n" + "=" * 50)
    print("Demo complete!")
