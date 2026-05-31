# CITYMIND - OSF Preregistration

## Registration Information

| Field | Value |
|-------|-------|
| **Registration DOI** | 10.17605/OSF.IO/AN2HV |
| **OSF Project** | https://osf.io/r7ebg |
| **Registration Date** | May 31, 2026 |
| **License** | MIT License |
| **Resource Type** | Analytic Code, Materials, Papers |

## Overview

**CITYMIND** is an Urban Human Systems Intelligence framework designed to model and monitor five analytically independent urban subsystems: Transport Flow, Population Density, Energy Consumption, Mobility Behavior, and Infrastructure Load.

Each subsystem is governed by its own domain-specific equations and validated independently. The subsystem outputs are aggregated into a composite Urban Health Index (UHI) through an AI-assisted dynamic weighting mechanism. Artificial Intelligence operates strictly as a bounded optimization and aggregation layer and does not replace domain-specific urban system models.

The framework provides real-time urban condition assessment, anomaly detection, predictive stress monitoring, and governance-oriented decision support for smart city operations.

## Research Questions

| # | Research Question |
|---|-------------------|
| **RQ1** | Can an urban monitoring framework based on analytically independent subsystem models provide a reliable composite assessment of overall urban condition through a unified Urban Health Index (UHI)? |
| **RQ2** | Does preserving structural independence between Transport Flow, Population Density, Energy Consumption, Mobility Behavior, and Infrastructure Load subsystems improve subsystem interpretability while maintaining city-scale assessment capability? |
| **RQ3** | Can AI-assisted dynamic weighting improve Urban Health Index accuracy compared with a fixed equal-weight aggregation approach? |
| **RQ4** | Can the CITYMIND framework detect emerging subsystem stress conditions and urban anomalies with actionable lead times prior to critical operational degradation? |
| **RQ5** | Can a composite Urban Health Index support governance-oriented classification of urban conditions into operational categories suitable for real-time decision support? |

## Hypotheses

| # | Hypothesis |
|---|------------|
| **H1** | The AI-assisted Urban Health Index will achieve prediction accuracy within predefined validation bounds when compared with independent urban condition assessments. |
| **H2** | Dynamic AI-calibrated weighting will outperform equal-weight aggregation in reproducing independently assessed urban system conditions. |
| **H3** | Independent subsystem modeling will preserve domain-specific analytical fidelity while enabling meaningful cross-domain urban assessment through aggregation. |
| **H4** | Multivariate anomaly detection applied to subsystem score streams will identify urban stress events before critical threshold exceedance. |
| **H5** | The four-level CITYMIND governance classification will provide a consistent operational interpretation of urban system condition across different city profiles. |

## Governing Equations

### Transport Flow Subsystem (TFS)
```

T_score = 1 - (V_demand / C_capacity) + ε_T(t)
T(v) = T₀·[1 + α·(V/C)^β]

```

### Population Density Subsystem (PDS)
```

P_score = 1 - |(Pop/Area) - Density_opt| / Density_max

```

### Energy Consumption Subsystem (ECS)
```

E_score = (Supply_grid - Demand_urban) / Supply_grid

```

### Mobility Behavior Subsystem (MBS)
```

M_score = (Trips_public + Trips_active) / Total_trips
P(choice) = exp(V)/Σexp(V)

```

### Infrastructure Load Subsystem (ILS)
```

I_score = 1 - (Load_infra / Load_critical)
L_geo = (Πᵢ load_i)^(1/6)

```

### Urban Health Index (UHI)
```

UHI(t) = w_T·T_score + w_P·P_score + w_E·E_score + w_M·M_score + w_I·I_score
Σwᵢ = 1.0, wᵢ ≥ 0

```

## Governance Thresholds

| Signal | UHI Range | Status | Action |
|--------|-----------|--------|--------|
| 🟢 | UHI ≥ 0.85 | OPTIMIZED URBAN FLOW | Normal operation — continuous monitoring |
| 🟠 | 0.70 ≤ UHI < 0.85 | STRESSED SUBSYSTEM WARNING | Enhanced monitoring — targeted anomaly detection |
| 🟠 | 0.55 ≤ UHI < 0.70 | SYSTEMIC MITIGATION PHASE | Apply balancing measures — route rerouting |
| 🔴 | UHI < 0.55 | CRITICAL INFRASTRUCTURE BREACH | Emergency shutdown — evacuation |

## Validation Metrics

| Metric | Target |
|--------|--------|
| UHI Accuracy | ±4.2% |
| TFS Error | ±3.73% |
| ECS Error | ±3.6% |
| Anomaly Detection | 91.6% |
| Warning Lead Time | 24-48 hours |

## Subjects & Keywords

### Subjects
- Engineering
- Artificial Intelligence and Robotics
- Urban Studies and Planning
- Civil Engineering
- Social and Behavioral Sciences
- Civil and Environmental Engineering
- Computer Sciences
- Physical Sciences and Mathematics
- Transportation Engineering

### Keywords
AI-Assisted Aggregation, Anomaly Detection, CITYMIND, Computational Modeling, Computational Urban Systems, Data Science, Dynamic Weighting, Energy Consumption, Engineering Pipeline, Infrastructure Engineering, Infrastructure Load, Infrastructure Monitoring, Mobility Behavior, Population Density, Predictive Monitoring, Smart Cities, System Engineering, Transport Flow, UHI, Urban Analytics, Urban Governance, Urban Health Index, Urban Human Systems Intelligence, Urban Intelligence, Urban Resilience, Urban Systems Modeling

## Data Statement

**Foreknowledge of data or evidence:** Data does not yet exist. No part of the data that will be used for this analysis plan exists, and no part will be generated until after this plan is registered.

**Explanation:** The present registration documents the CITYMIND framework prior to the collection and analysis of operational urban monitoring data. The registration specifies the subsystem architecture, governing equations, aggregation methodology, validation criteria, governance thresholds, and planned analytical procedures in advance. No city-specific operational dataset has been used to determine the hypotheses, model structure, weighting methodology, anomaly detection framework, or evaluation procedures described in this registration.

## Study Type

**Simulation study:** Using existing or synthetic data to assess performance of a model, mimic operation of an existing or proposed system, or predict possible outcomes in a controlled context. This may include demonstration of methods, many varieties of modeling, prediction of policy impacts, simulating behavior or outcomes in a population, and other designs.

**Intention for causal interpretation:** Indirect inference on causal relationship(s). This study is intended to examine a potential causal relationship but is not designed to isolate the specific causal effect.

## Affiliated Institutions

No affiliated institutions

## Funder Names

No information

---

*Registration Date: May 31, 2026*
*DOI: 10.17605/OSF.IO/AN2HV*
*OSF Project: https://osf.io/r7ebg*
