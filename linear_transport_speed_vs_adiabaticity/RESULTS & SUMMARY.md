# Linear Transport Speed vs. Adiabaticity

## Scientific purpose

tau_transport >> 2*pi/omega_z

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **zone_hop_um:** `250.0`
- **tau_s:** `2.4999999999999998e-05`
- **omega_z_rad_s:** `7539822.368615503`
- **adiabaticity:** `0.0053`
- **peak_velocity_m_s:** `18.75`
- **peak_acceleration_m_s2:** `2310000.0`
- **heating_phonons_per_hop:** `0.05`
- **swap_fidelity:** `0.99995`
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
