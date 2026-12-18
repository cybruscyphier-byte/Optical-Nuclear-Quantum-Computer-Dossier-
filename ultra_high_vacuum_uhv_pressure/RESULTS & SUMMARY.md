# Ultra-High Vacuum (UHV) Pressure

## Scientific purpose

P < 10^-11 Torr

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **cryo_xhv_torr:** `1e-14`
- **room_uhv_torr:** `1e-11`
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
