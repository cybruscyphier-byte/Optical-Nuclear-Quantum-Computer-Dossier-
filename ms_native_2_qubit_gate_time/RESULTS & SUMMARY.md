# MS Native 2-Qubit Gate Time

## Scientific purpose

tau_MS=2*pi*K/delta=pi*sqrt(K)/(eta*Omega)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **eta:** `0.09756`
- **effective_rabi_hz:** `100000.0`
- **tau_ms_s:** `5.1250512505125055e-05`
- **engineering_tau_ms_s:** `9.999999999999999e-05`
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
