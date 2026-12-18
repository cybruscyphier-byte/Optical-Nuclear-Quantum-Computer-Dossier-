# Junction / Corner Crossing Heating & RF Barrier

## Scientific purpose

measured heating and pseudopotential barrier

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **transport:** `{'zone_hop_um': 250.0, 'shuttle_time_us': 25.0, 'peak_velocity_m_s': 18.75, 'peak_acceleration_m_s2': 2310000.0, 'adiabaticity_parameter': 0.0053, 'heating_phonons_per_hop': 0.05, 'dac_bits': '16-20', 'dac_rate_ms_s': '50-100', 'voltage_sweep_v': '5-15', 'swap_fidelity': 0.99995}`
- **status:** `CALIBRATION_TARGET`

## Interpretation

- `PASS` indicates a completed calculation or successful script check.
- `CALIBRATION_TARGET` indicates an engineering setpoint, not a measured result.
- `PRE_FABRICATION_TARGET` indicates that live hardware has not produced measurements.
- `DATA_NOT_SUPPLIED` identifies missing spectroscopy or apparatus evidence.

## Reproduction

Run this script with:

```powershell
python run.py
```
