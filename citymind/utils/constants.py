"""Urban constants and governance thresholds for CITYMIND."""

# Urban subsystem constants
URBAN_CONSTANTS = {
    "transport": {
        "default_capacity": 10000,
        "ai_correction_max": 0.05
    },
    "population": {
        "optimal_density": 5000,
        "max_density": 20000,
        "area_km2": 100
    },
    "energy": {
        "default_supply": 1000,
        "critical_deficit_ratio": 0.95
    },
    "mobility": {
        "sustainable_target": 0.6,
        "active_modes": ["walking", "cycling"]
    },
    "infrastructure": {
        "critical_load_limit": 0.8,
        "warning_load_limit": 0.6
    }
}

# Governance thresholds (UHI)
GOVERNANCE_THRESHOLDS = {
    "optimized": 0.85,
    "stressed": 0.70,
    "mitigation": 0.55,
    "critical": 0.55
}

# AI enhancement bounds
AI_BOUNDS = {
    "weight_sum": 1.0,
    "max_correction": 0.05,
    "forecast_horizon_hours": 48,
    "anomaly_threshold": 2.0
}
