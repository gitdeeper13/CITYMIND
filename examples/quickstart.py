"""Quick start example for CITYMIND."""

from citymind import CityMindAssessor


def main():
    # Initialize assessor
    assessor = CityMindAssessor()
    
    # Run assessment
    result = assessor.evaluate()
    
    # Print results
    print("=" * 50)
    print("CITYMIND Urban Health Assessment")
    print("=" * 50)
    print(f"Urban Health Index (UHI): {result.uhi_result.uhi:.3f}")
    print(f"Urban Signal: {result.uhi_result.signal.value}")
    print()
    print("Subsystem Scores:")
    print(f"  🚗 Transport: {result.uhi_result.transport_score:.3f}")
    print(f"  👥 Population: {result.uhi_result.population_score:.3f}")
    print(f"  ⚡ Energy: {result.uhi_result.energy_score:.3f}")
    print(f"  🚶 Mobility: {result.uhi_result.mobility_score:.3f}")
    print(f"  🏗️ Infrastructure: {result.uhi_result.infrastructure_score:.3f}")
    print()
    print(f"AI Enhancement: {'Enabled' if assessor.ai_enhancement else 'Disabled'}")
    print(f"Anomaly Detected: {result.anomaly_detected}")
    
    if result.forecast_uhi:
        print(f"48h Forecast: {result.forecast_uhi:.3f}")


if __name__ == "__main__":
    main()
