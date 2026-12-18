# Two-Photon Raman Rabi Frequency

## Scientific purpose

Omega_1Q=Omega1*Omega2/(2*Delta_opt)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **omega1_rad_s:** `6283185.307179586`
- **omega2_rad_s:** `6283185.307179586`
- **detuning_rad_s:** `628318530.7179586`
- **omega1q_rad_s:** `31415.926535897932`
- **omega1q_hz:** `5000.0`
- **status:** `FORMULA_CHECK`
- **note:** `Illustrative 1 MHz beams and 100 MHz detuning demonstrate the supplied Raman relation.`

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
