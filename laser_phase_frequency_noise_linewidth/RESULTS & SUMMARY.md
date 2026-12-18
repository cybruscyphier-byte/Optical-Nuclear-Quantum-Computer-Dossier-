# Laser Phase / Frequency Noise & Linewidth

## Scientific purpose

Delta_nu << 1/tau_gate

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **laser:** `{'vuv_wavelength_nm': 148.3821, 'vuv_linewidth_hz_room': 1.0, 'vuv_linewidth_hz_cryo': 10.0, 'rin_dbc_hz': -120.0, 'rms_jitter_fraction': 0.001, 'bb1_tolerance': 0.012, 'diode_linewidth_hz': 100000.0, 'diode_rin_dbc_hz': -130.0}`
- **status:** `CALIBRATION_TARGET`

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
