# Debye-Waller Rabi Attenuation

## Scientific purpose

Omega_n=Omega0 exp(-eta^2/2)L_n^0(eta^2)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **eta_stretch:** `0.09756`
- **n:** `0`
- **attenuation_n0:** `0.9952523291880029`
- **omega_n0_hz:** `3918.9553340271395`
- **formula:** `Omega_n=Omega0*exp(-eta^2/2)*L_n^0(eta^2)`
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
