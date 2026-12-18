# Spontaneous Raman Scattering Error (1Q)

## Scientific purpose

eps_scat_1Q ~ pi*Gamma/Delta*branching

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **formula:** `eps_scat_1Q ~ pi*Gamma/Delta*branching`
- **defaults:** `{'type': 'raman_scatter'}`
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
