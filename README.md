# System Verification

## Overview

This repository directory contains executable verification records for the
229Th3+ optical nuclear quantum-computer study. It includes analytical
calculations, supplied hardware-calibration targets, package smoke checks,
machine-readable results, and professional Markdown and text summaries.

The directory is organized by scientific subsystem rather than numbered
sequence. This layout is suitable for GitHub browsing, direct script execution,
and independent review.

## Top-Level Sections

| Section | Purpose |
|---|---|
| [Atomic Structure & Isotope Selection Criteria](ATOMIC%20STRUCTURE%20&%20ISOTOPE%20SELECTION%20CRITERIA/) | Isotope, nuclear-spin, transition, linewidth, and abundance checks |
| [Trap Confinement, Vacuum & Motional Physics](TRAP%20CONFINEMENT,%20VACUUM%20&%20MOTIONAL%20PHYSICS/) | Vacuum, RF trap, Mathieu parameters, spacing, micromotion, and heating |
| [Cooling & Motional State Verification](COOLING%20&%20MOTIONAL%20STATE%20VERIFICATION/) | Cooling limits, Lamb-Dicke parameters, thermometry, and sympathetic cooling |
| [QCCD Transport & Shuttling](QCCD%20TRANSPORT%20&%20SHUTTLING%20VERIFICATION%20%28QUANTINUUM-STYLE%29/) | Transport trajectories, barrier models, phase tracking, and recooling |
| [Laser, Optics & Control](LASER,%20OPTICS%20&%20CONTROL%20SYSTEM%20SPECIFICATIONS/) | Beam geometry, Raman control, AC-Stark control, RIN, linewidth, and stability |
| [Coherence & SPAM](COHERENCE%20&%20SPAM%20VERIFICATION%20METRICS/) | Initialization, fluorescence readout, coherence times, and leakage |
| [Gate Operation & Noise Budget](GATE%20OPERATION%20&%20NOISE%20BUDGET%20EQUATIONS%20%28SIMULATION%20VERIFICATION%29/) | Single-qubit, MS gates, motional, scattering, dephasing, and calibration errors |
| [System-Level Benchmarking](SYSTEM-LEVEL%20BENCHMARKING%20&%20VERIFICATION%20PROTOCOLS/) | RB, tomography, Bell states, leakage, quantum volume, and logical benchmarking |

## Scientific Scope

The authoritative calibration source is
[229Th3plus_authoritative_calibration.json](229Th3plus_authoritative_calibration.json).

This repository makes the following distinctions explicit:

- **Analytical calculation:** a direct equation using supplied constants.
- **Engineering calibration target:** a required operating setpoint, not measured performance.
- **Pre-fabrication benchmark:** a simulation or design target.
- **Measured result:** reserved for a live instrument dataset and uncertainty record.
- **No physical hardware claims:** the current physical measured hardware count is zero.

## Item Structure

Each of the 95 checklist items contains:

- `run.py` - standalone executable Python script
- `item.json` - machine-readable item definition
- `parameters.json` - source parameters and units
- `results.json` - generated result record
- `README.md` - item purpose and scientific boundary
- `SOURCE NOTES.txt` - provenance and interpretation
- `RESULTS & SUMMARY.md` - human-readable summary
- `RESULTS & SUMMARY.txt` - plain-text summary

## Execution

Run the complete verification workspace:

```powershell
python run_all.py
```

Run package integrations and software smoke tests:

```powershell
python run_package_integration.py
```

Validate folder and artifact completeness:

```powershell
python verify_dossier.py
```

Run one item independently:

```powershell
cd "<item-folder>"
python run.py
```

## Hardware Calibration Warning

Read [HARDWARE CALIBRATION & SYSTEM SPECIFICATION WARNING.md](HARDWARE%20CALIBRATION%20&%20SYSTEM%20SPECIFICATION%20WARNING.md)
before interpreting engineering specifications as demonstrated hardware performance.

See [DATA PROVENANCE.md](DATA%20PROVENANCE.md) for source handling and
[EXECUTION GUIDE.txt](EXECUTION%20GUIDE.txt) for command-line instructions.
