# Poisson / Decay Discriminator Threshold

## Scientific purpose

N_threshold minimizing equal error

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **threshold:** `5`
- **optimized_threshold:** `8`
- **optimized_fidelity:** `1.0`
- **false_dark:** `3.3121945479633094e-31`
- **false_bright:** `9.207207924350097e-19`
- **supplied_theory_fidelity:** `0.99999`
- **practical_range:** `[0.9995, 0.9998]`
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
