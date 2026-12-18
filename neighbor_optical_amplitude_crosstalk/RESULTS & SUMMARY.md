# Neighbor Optical Amplitude Crosstalk

## Scientific purpose

Omega_neighbor/Omega_target < 1e-2

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **waist_um:** `1.5`
- **spacing_a_um:** `5.77`
- **spacing_b_um:** `4.55`
- **neighbor_db_a:** `-128.5`
- **neighbor_db_b:** `-79.92`
- **neighbor_error_b:** `2.4e-08`
- **zone_db:** `-150.0`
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
