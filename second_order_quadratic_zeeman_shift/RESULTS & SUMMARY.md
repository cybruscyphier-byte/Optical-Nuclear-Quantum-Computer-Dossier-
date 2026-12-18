# Second-Order (Quadratic) Zeeman Shift

## Scientific purpose

Delta_omega_Z2 = alpha_Z2 * B^2

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **first_order_at_zero_field:** `d omega/dB = 0 at B ~ 0`
- **quadratic_form:** `Delta omega_Z2 = alpha_Z2 * B^2`
- **physical_hardware_measured:** `0`
- **status:** `DATA_NOT_SUPPLIED`
- **required_evidence:** `Measured or sourced alpha_Z2 and field calibration`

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
