# Dipole Transition Wavelengths

## Scientific purpose

UV (>= 313 nm) or Visible (400 - 700 nm)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **supplied_vuv_wavelength_nm:** `148.3821`
- **cooling_readout_repump_requirement:** `UV >= 313 nm or visible 400-700 nm`
- **wavelength_class:** `Nuclear VUV wavelength; separate cooling/readout chemistry is required`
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
