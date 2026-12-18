# Lamb-Dicke Parameter (Single Ion)

## Scientific purpose

eta_1 = Delta_k*sqrt(hbar/(2*M*omega_m))

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **delta_k_m_inv:** `42344631.240423106`
- **eta_com:** `0.18158023849294752`
- **eta_stretch:** `0.10483539957341971`
- **nbar_target:** `0.05`
- **lamb_dicke_dimensionless:** `0.012089507104090427`
- **target_pass:** `True`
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
