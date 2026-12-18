# Sideband Asymmetry Thermometry

## Scientific purpose

nbar = R/(1-R), R=IRSB/IBSB

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **example_rsb_bsb_ratio:** `0.047619`
- **derived_nbar:** `0.049999947500002626`
- **target_nbar:** `0.05`
- **status:** `ILLUSTRATIVE_TARGET`
- **note:** `No measured RSB/BSB hardware histogram supplied; the example uses the 0.05-phonon target.`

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
