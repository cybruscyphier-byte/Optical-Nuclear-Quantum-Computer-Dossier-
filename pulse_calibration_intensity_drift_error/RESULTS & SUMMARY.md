# Pulse Calibration / Intensity Drift Error

## Scientific purpose

eps=(pi^2/16)*(DeltaOmega/Omega)^2

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **thermal_infidelity:** `1.173508457818114e-05`
- **heating_infidelity:** `3.36e-05`
- **calibration_infidelity:** `6.168502750680848e-07`
- **total_model_infidelity:** `4.595193485324922e-05`
- **engineering_two_qubit_target_infidelity:** `0.00035799999999996945`
- **target_pass:** `True`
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
