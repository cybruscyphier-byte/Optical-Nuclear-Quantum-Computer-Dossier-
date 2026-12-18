# Equilibrium Ion Positions & Minimum Spacing

## Scientific purpose

d_min formula with 2.018/N^0.559

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **calculated_spacing_a_m:** `5.769736286842224e-06`
- **calculated_spacing_a_um:** `5.769736286842224`
- **calculated_spacing_b_m:** `4.556304292751156e-06`
- **calculated_spacing_b_um:** `4.556304292751157`
- **engineering_targets_um:** `[5.77, 4.55]`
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
