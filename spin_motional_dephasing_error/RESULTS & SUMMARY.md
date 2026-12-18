# Spin + Motional Dephasing Error

## Scientific purpose

eps=tau/T2_spin+tau/T2_motional

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **formula:** `eps=tau/T2_spin+tau/T2_motional`
- **defaults:** `{'type': 'dephasing_error'}`
- **status:** `SUPPORTED_FORMULA`
- **explanation:** `The formula and its output interface are retained for independent replay.`
- **required_input:** `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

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
