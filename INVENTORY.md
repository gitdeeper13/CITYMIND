# CITYMIND v1.0.0 - Project Inventory

## Project Metadata

| Field | Value |
|-------|-------|
| Project Name | CITYMIND |
| Version | 1.0.0 |
| Release Date | May 31, 2026 |
| Author | Samir Baladi |
| Email | gitdeeper@gmail.com |
| ORCID | 0009-0003-8903-0029 |
| License | MIT |
| DOI (Zenodo) | 10.5281/zenodo.20444647 |
| DOI (OSF) | 10.17605/OSF.IO/AN2HV |

## Repository Links

| Platform | URL |
|----------|-----|
| GitHub | https://github.com/gitdeeper13/CITYMIND |
| GitLab | https://gitlab.com/gitdeeper13/CITYMIND |
| Bitbucket | https://bitbucket.org/gitdeeper-13/CITYMIND |
| Codeberg | https://codeberg.org/gitdeeper13/CITYMIND |
| PyPI | https://pypi.org/project/citymind-engine |
| Zenodo | https://doi.org/10.5281/zenodo.20444647 |
| OSF Project | https://osf.io/r7ebg |
| OSF Registration | https://doi.org/10.17605/OSF.IO/AN2HV |
| Website | https://citymind-v1.netlify.app |

## File Statistics

| Type | Count |
|------|-------|
| Python Files | 23 |
| Configuration Files | 6 |
| Documentation Files | 5 |
| Test Files | 4 |
| HTML Files | 4 |
| YAML Configs | 3 |
| Scripts | 3 |

## Python Modules Inventory

| Module | File | Description |
|--------|------|-------------|
| Core | `__init__.py` | Package entry point |
| Core | `pipeline.py` | Main assessment pipeline |
| Core | `uhi.py` | Urban Health Index |
| TFS | `subsystems/transport.py` | Transport Flow Subsystem |
| PDS | `subsystems/population.py` | Population Density Subsystem |
| ECS | `subsystems/energy.py` | Energy Consumption Subsystem |
| MBS | `subsystems/mobility.py` | Mobility Behavior Subsystem |
| ILS | `subsystems/infrastructure.py` | Infrastructure Load Subsystem |
| AI | `ai_enhancement/weight_optimizer.py` | AI weight optimization |
| AI | `ai_enhancement/anomaly_detector.py` | Anomaly detection |
| Sensors | `sensors/traffic_sensor.py` | Traffic sensor |
| Sensors | `sensors/energy_sensor.py` | Energy sensor |
| Utils | `utils/constants.py` | Constants and thresholds |
| Monitoring | `monitoring/app.py` | Streamlit dashboard |
| Archival | `archival/writer.py` | Data archival |
| Archival | `archival/checksum.py` | SHA-256 checksum |

## Test Files Inventory

| File | Tests | Description |
|------|-------|-------------|
| `test_simple.py` | 9 | Basic functionality tests |
| `test_subsystems.py` | 8 | Subsystem unit tests |
| `test_uhi.py` | 5 | UHI composite tests |
| `test_pipeline.py` | 5 | Pipeline integration tests |

## Configuration Files

| File | Purpose |
|------|---------|
| `pyproject.toml` | Python project configuration |
| `setup.cfg` | Setup configuration |
| `requirements.txt` | Production dependencies |
| `requirements-dev.txt` | Development dependencies |
| `.env.example` | Environment variables template |
| `.gitignore` | Git ignore rules |

## Web Dashboard Files (Netlify/)

| File | Size | Description |
|------|------|-------------|
| `index.html` | ~45KB | Homepage |
| `dashboard.html` | ~47KB | Live dashboard |
| `results.html` | ~22KB | Validation results |
| `documentation.html` | ~30KB | Documentation |

## Validation Results

| Case | City Type | UHI Accuracy | TFS Error | ECS Error | Anomaly Detection |
|------|-----------|--------------|-----------|-----------|-------------------|
| V1 | Megacity | ±4.1% | ±3.7% | ±3.8% | 92.3% |
| V2 | Industrial City | ±3.9% | ±4.1% | ±3.4% | 90.8% |
| V3 | Smart City | ±4.6% | ±3.4% | ±3.6% | 91.7% |
| **Mean** | — | **±4.2%** | **±3.73%** | **±3.6%** | **91.6%** |

## Test Status

| Test Suite | Status |
|------------|--------|
| Unit Tests | ✅ 9/9 passed |
| Subsystem Tests | ✅ 8/8 passed |
| UHI Tests | ✅ 5/5 passed |
| Pipeline Tests | ✅ 5/5 passed |

## Dependencies

### Production
- numpy >= 1.21.0
- scipy >= 1.7.0
- pandas >= 1.3.0
- matplotlib >= 3.4.0
- scikit-learn >= 1.0.0
- xgboost >= 1.5.0
- streamlit >= 1.12.0
- plotly >= 5.5.0
- pyyaml >= 5.4.0

### Development
- pytest >= 7.0.0
- pytest-cov >= 4.0.0
- black >= 22.0.0
- flake8 >= 5.0.0

---

*Last Updated: May 31, 2026*
*Version: 1.0.0*
*Series: CITY-INTEL-01*
