# Normal Mode Eigenvectors & Eigenfrequencies

## Scientific purpose

Coulomb + trap Hessian diagonalization

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **mode_count:** `3`
- **com_hz:** `1200000.0`
- **stretch_hz:** `2078460.9690826526`
- **stretch_target_hz:** `2078500.0`
- **separation_hz:** `39.03091734740883`
- **status:** `PASS`
- **method:** `Analytical COM/stretch diagnostic; full three-ion Coulomb Hessian eigenproblem pending trap geometry`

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
