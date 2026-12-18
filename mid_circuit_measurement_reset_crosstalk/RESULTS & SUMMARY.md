# Mid-Circuit Measurement & Reset Crosstalk

## Scientific purpose

eps_MCMR < 1e-3

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **readout:** `{'window_ms': 1.0, 'gamma_hz': 11435397.259066846, 'saturation': 2.5, 'na': 0.55, 'collection_efficiency': 0.02293, 'bright_mean': 93.5, 'bright_conservative': 41.6, 'dark_mean_low': 0.021, 'dark_mean_high': 0.025, 'threshold': 5, 'f_theory': 0.99999, 'f_practical_low': 0.9995, 'f_practical_high': 0.9998}`
- **physical_hardware_measured:** `0`
- **status:** `PRE_FABRICATION_TARGET`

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
