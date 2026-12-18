# Mathieu a_z

## Scientific purpose

a_z = (4 * e * U_DC) / (M * Omega_RF^2 * z0^2); target |a| << q^2

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **q_rf:** `0.3771`
- **a_z:** `0.00709`
- **a_r:** `-0.00355`
- **nu_rf_hz:** `28500000.0`
- **v_rf_v:** `450.0`
- **nu_r_hz:** `3800000.0`
- **nu_z_a_hz:** `1200000.0`
- **q_stability_target_pass:** `True`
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
