# VoltNexX — Grid Disturbance and Inverter Current Response

**Prince Kumar | Sandip University | v1.0 | 27 December 2026**

Source: https://github.com/iamprince3/VoltNexX — commit `06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398`

## 1. Project metadata
Target: Python / NumPy / Streamlit / Plotly; no physical PLC

## 2. Executive summary
Voltage dips raise current demand for a prescribed active-power target. Examine the difference between unconstrained demand and the limited current-response proxy.

A deterministic balanced three-phase RMS model imposes voltage, frequency and load disturbances, calculates demand, applies reference clamp and simulates first-order response. UI exports waveform/indicator CSV or JSON.

> **Recorded evidence:** Prior documented preview: 8 tests passed. Default evidence records min voltage 0.80 p.u., modeled current peak 17.32 A and configured limit 17.32 A; separate UI capture reports 18.04 A demand before limiting.

> **Scope:** Educational average/RMS model; no switching, closed-loop inverter controller, PLL, DC link, reactive-power calibration, hardware or grid-code certification.

## 3. Software & PC environment
| Dependency | Requirement |
| --- | --- |
| Python | Requirements declared in requirements.txt |
| Numerics | numpy>=1.26,<3; pandas>=2.2 |
| UI | streamlit>=1.40; plotly>=5.24 |
| Tests | pytest>=8.0 |
| Local access | Streamlit loopback; no device IPs |

## 4. System architecture and BOM

```mermaid
flowchart LR
  N0["Scenario controls"] --> N1
  N1["Input validation"] --> N2
  N2["Demand and clamp"] --> N3
  N3["First-order response"]
```

| Component | Specification | Qty |
| --- | --- | --- |
| Software | Python runtime | 1 |
| Numerical libs | NumPy / pandas | 1 set |
| Visual app | Streamlit / Plotly | 1 |
| Physical inverter, sensors | Not connected | 0 |

Local Streamlit browser to Python process only; no Modbus, PROFINET or PLC addresses.

## 5. I/O and tags
| Address | Tag | Type | Meaning |
| --- | --- | --- | --- |
| Config | duration_s, dt_s | s | 5.0, 0.002 defaults |
| Config | grid_voltage_kv | kV | 0.4 default |
| Config | power_kw | kW | 10 default |
| Config | current_limit_pu | p.u. | 1.2 default |
| Output | current_demand_a, current_a | A | Unconstrained demand and proxy response |
| Output | grid_frequency_hz, grid_voltage_pu | Hz, p.u. | Prescribed disturbances |

## 6. Sequence
1. Set nominal grid voltage, frequency, power and duration.
2. Select dip, frequency and load steps.
3. Validate timing and ranges.
4. Generate prescribed grid waveform; compute demand and limited reference.
5. Integrate first-order current proxy; review plot and export configuration plus outputs.

Interactive scenario / export, not PLC Auto/Manual.

## 7. Program structure
| Layer | Responsibility |
| --- | --- |
| src/voltnexx/engine.py | SimulationConfig, validate_config, simulate and metrics |
| app.py | Scenario controls, plots and export |
| tests/test_engine.py | Unit test coverage |
| docs/portfolio/ | Archived waveforms and UI |

## 8. Key logic
### Balanced three-phase current
I_nom = P_kW/(sqrt(3) × V_LL,kV); unity power factor. I_demand = I_nom × load_multiplier / max(voltage_pu, 0.1).

### Reference limit and discrete lag
I_limit = limit_pu × I_nom; I_ref = min(I_demand, I_limit); alpha = 1 − exp(−dt/tau), I[k] = I[k−1] + alpha × (I_ref[k] − I[k−1]).

### Observed evidence distinction
Archived modeled current peak 17.32 A is not the 18.04 A separate UI peak demand. Inputs differ by scenario and should be retained alongside results.

## 9. Safety / alarms
| Condition | Cause | Action |
| --- | --- | --- |
| ValueError | Invalid time/step/voltage/power range | Correct configuration and run again |
| Current-limit indicator | Demand above modeled clamp | Compare demand and current reference, not field performance |
| No plots | Local process/dependency unavailable | Restore requirements and restart Streamlit |

## 10. Commissioning
1. Clone or download the repository.
2. Create a Python virtual environment on the new PC.
3. python -m pip install -r requirements.txt
4. python -m pytest -q
5. python -m streamlit run app.py
6. Open local URL printed by Streamlit. Load scenario, verify waveforms, export CSV or JSON.

## 11. Troubleshooting
| Issue | Response |
| --- | --- |
| Dependency mismatch | Use isolated environment and requirements; document package versions. |
| Current demand exceeds clamp | This is expected and not current limit failure. |
| Physical accuracy uncertainty | Add hardware/model comparison before field claims. |
| Timing or sample count rejected | Review validate_config restrictions. |

## 12. HMI / evidence and conclusion
VoltNexX provides a repeatable way to examine prescribed grid disturbances and current limiting. Future work should address switching and closed-loop dynamics separately, with external measured validation.

![Published actual application capture](https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/docs/portfolio/app-screenshot.jpg?raw=true)

![Archived modeled waveform outputs](https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/docs/portfolio/default-waveforms.png?raw=true)

![Preview from annotated existing evidence, not continuous recording](https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/docs/showcase/poster.png?raw=true)

Sources:
- https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/README.md
- https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/src/voltnexx/engine.py
- https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/tests/test_engine.py
- https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/docs/model-assumptions.md
- https://github.com/iamprince3/VoltNexX/blob/06d9aa62c4961873cb0a9a2bc4e0e8806ebcc398/docs/showcase/CASE_STUDY.md