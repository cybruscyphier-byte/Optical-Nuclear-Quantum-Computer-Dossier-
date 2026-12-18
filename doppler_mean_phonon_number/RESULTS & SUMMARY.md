# Doppler Mean Phonon Number

## Scientific purpose

n_bar_D = k_B*T_D/(hbar*omega_m)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **gamma_hz:** `11435397.259066846`
- **doppler_temperature_k:** `4.367311194087325e-05`
- **mode_hz:** `1200000.0`
- **doppler_nbar:** `0.7583333333333332`
- **status:** `ILLUSTRATIVE_CALCULATION`
- **warning:** `Readout Gamma is not necessarily the exact Doppler-cooling linewidth.`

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
