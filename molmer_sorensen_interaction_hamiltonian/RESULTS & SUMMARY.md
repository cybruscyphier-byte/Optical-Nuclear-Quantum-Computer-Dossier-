# Molmer-Sorensen Interaction Hamiltonian

## Scientific purpose

H_MS = hbar*eta*Omega/2*(sx1+sx2)*(a e^-idt+a^dag e^idt)

This script is a standalone executable record for the 229Th3+ stretch-mode dossier.
It reports direct analytical results, engineering targets, or pre-fabrication limitations.

## Result

- **formula:** `H_MS = hbar*eta*Omega/2*(sx1+sx2)*(a e^-idt+a^dag e^idt)`
- **defaults:** `{'type': 'ms_hamiltonian'}`
- **status:** `SUPPORTED_FORMULA`
- **explanation:** `The formula and its output interface are retained for independent replay.`
- **required_input:** `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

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
