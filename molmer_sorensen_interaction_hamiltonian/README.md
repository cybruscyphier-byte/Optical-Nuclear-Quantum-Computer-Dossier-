# Molmer-Sorensen Interaction Hamiltonian

## Scientific question

H_MS = hbar*eta*Omega/2*(sx1+sx2)*(a e^-idt+a^dag e^idt)

## Purpose

This item is a standalone verification record in the Optical Nuclear Quantum Computer dossier.
It computes or exposes the corresponding 229Th3+ stretch-mode value using the supplied
hardware-calibration block. It does not infer a live apparatus measurement that was not
provided.

## Included files

- `run.py` - executable Python calculation and package checks
- `item.json` - machine-readable item metadata
- `parameters.json` - complete source parameters and units
- `results.json` - generated result record
- `RESULTS & SUMMARY.md` - detailed human-readable summary
- `RESULTS & SUMMARY.txt` - plain-text export
- `README.md` - this scientific explanation

## Status policy

- `PASS` means the calculation or script check completed consistently.
- `CALIBRATION_TARGET` means the value is an engineering setpoint.
- `PRE_FABRICATION_TARGET` means no physical hardware count is claimed.
- `DATA_NOT_SUPPLIED` means atomic spectroscopy or an apparatus dataset is required.

## Execution

```powershell
python run.py
python run.py --output-dir .
```

## Scientific boundary

Uses supplied 229Th3+ calibration targets, analytical formulas, or explicit pre-fabrication status.
Any value marked as a target must be independently measured and uncertainty-quantified
before it is used as a hardware certification claim.
