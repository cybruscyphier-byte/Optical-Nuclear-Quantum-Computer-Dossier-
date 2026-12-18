# Excess Micromotion Modulation Index

## Scientific purpose

beta_mm = (Delta_k*x_mm)/2 < 0.05

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **stray_field_v_m:** `0.5`
- **delta_x_dc_nm:** `1.11`
- **x_emm_nm:** `0.209`
- **v_emm_m_s:** `0.0374`
- **beta_mm:** `0.00885`
- **second_order_doppler_fraction:** `-3.9e-21`
- **dc_stark_fraction:** `-1e-21`
- **status:** `CALIBRATION_TARGET`
- **target_pass:** `True`
- **note:** `Micromotion values are engineering calibration targets, not live measured hardware results.`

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
