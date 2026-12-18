# Motional Heating Rate

## Scientific purpose

n_dot = e^2*S_E/(4*M*hbar*omega_m)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **mode_hz:** `2078500.0`
- **room_com:** `{'n_dot': 336.0, 'se': 3.0470993097569857e-12}`
- **room_stretch:** `{'n_dot': 0.672, 'se': 6.09e-15}`
- **cryo_upper:** `{'n_dot': 5.0, 'se': 4.53e-14}`
- **cryo_goal:** `{'n_dot': 0.1, 'se': 9.07e-16}`
- **supplied_room_com_psd:** `1.47e-12`
- **status:** `PASS`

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
