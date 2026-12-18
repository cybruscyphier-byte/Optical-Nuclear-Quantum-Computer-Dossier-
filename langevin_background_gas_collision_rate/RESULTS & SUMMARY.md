# Langevin Background Gas Collision Rate

## Scientific purpose

Gamma_col = n_gas * k_Langevin (< 10^-4 s^-1/ion)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **langevin_coefficient_m3_s:** `4.43e-15`
- **pressures:** `{'1e-14': {'density_m3': 321882438.37982476, 'collision_rate_s_inv': 1.4259392020226237e-06, 'mean_interval_s': 701292.1719113619, 'mean_interval_h': 194.8033810864894}, '1e-11': {'density_m3': 321882438379.8247, 'collision_rate_s_inv': 0.0014259392020226234, 'mean_interval_s': 701.2921719113621, 'mean_interval_h': 0.19480338108648945}}`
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
