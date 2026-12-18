# Anomalous Electric-Field Noise PSD

## Scientific purpose

S_E(omega_m), approximate d^-4 scaling

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **heating_psd:** `{'room_com_n_dot': 336.0, 'room_com_se_v2_m2_hz': 1.47e-12, 'room_stretch_n_dot_eff': 0.672, 'room_stretch_se_v2_m2_hz': 6.09e-15, 'cryo_stretch_n_dot_upper': 5.0, 'cryo_stretch_se_upper': 4.53e-14, 'cryo_goal_n_dot_eff': 0.1, 'cryo_goal_se': 9.07e-16}`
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
