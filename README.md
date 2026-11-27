# Optical-Nuclear-Quantum-Computer-Dossier-
An optical nuclear quantum computer uses laser-controlled nuclear states as qubits. In a thorium-229 design, vacuum-ultraviolet light manipulates the qubits, while trapped-ion motion can link them for quantum gates. Precise control, readout and error correction are key to making the architecture practical.

# 229Th3+ simulation starter

Runnable Python/NumPy/SciPy models for a selected nuclear qubit, the 10 nuclear
magnetic sublevels, VUV pulse dynamics, a two-ion motional-force diagnostic,
fluorescence-readout statistics, and Monte Carlo gate-error estimates.
Optional QuTiP versions of the nuclear and motional solvers are also included.

## Status and scope

This is a research simulation scaffold, not a validated device model. The
numbers in `config.py` are user-supplied assumptions. The code deliberately
keeps reported transition references, calculated quantities, and proposed
performance targets separate. In particular:

- The 8.355733 eV solid-state reference and 8.355733552 eV frequency-derived
  reference are different inputs. The supplied 8.355733552 eV value differs
  from h times the supplied comb frequency by about 0.000000002 eV (about
  0.49 MHz expressed as a frequency offset); the code flags this instead of
  silently reconciling it.
- The 5.77 um equilibrium spacing at 1.20 MHz and 4.55 um at 1.71 MHz are
  independently calculated for two equal-mass, charge +3 ions.
- A 5 mW beam with a 1.5 um waist and the supplied effective M1 matrix
  element gives an estimated bare carrier Rabi rate near 2 pi x 3.94 kHz.
  The code does not assume this implies a 5 us pulse. Such a pulse needs a
  separately measured or specified Rabi rate.
- The supplied trap section gives eta about 0.0975, while its bare-MS timing
  expression later uses eta=0.0081. Both are exposed in the consistency
  report; verify the effective wavevector, mode participation and convention.
- With bright mean 93.5 counts, dark mean 0.023 and threshold 5, the simple
  Poisson model gives a bright-to-dark error near 8.2e-35, not 2.47e-41, and
  a dark-to-bright error near 5.3e-11. These figures assume ideal Poisson
  counts and omit background, drift, leakage and correlated detection errors.
- The quoted 100 us MS gate and fidelities are targets, not derived or
  experimentally verified by this starter. The MS module simulates a
  spin-dependent force and reports motional return / spin-state diagnostics.
- Optical cycling, electronic branching ratios, hyperfine constants, trap
   fields, laser linewidth, motional heating, and state-detection rates must
   be measured or sourced for the actual apparatus. Default readout means are
   illustrative inputs, not predictions.

The explicit nuclear model contains six ground-manifold and four
excited-manifold states. Its transition amplitudes use rank-1 angular
coefficients normalized to the largest allowed coefficient for the selected
polarization. A measured reduced nuclear matrix element and electronic /
hyperfine coupling model are needed to predict absolute transition strengths.

## Install and run

From this directory (the default backend does not require QuTiP):

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[test]"
pytest
th229-sim --output results
```

The command writes JSON summaries and CSV trajectories to the output folder.
No data are uploaded. To install the optional QuTiP solvers, use
`python -m pip install -e ".[qutip]"`. For optional plots, install `.[plot]`.

## Modules

- `physics.py`: transition, VUV intensity / M1 Rabi estimate, ion spacing,
  normal-mode frequencies and Lamb-Dicke parameter.
- `nuclear_scipy.py`: default rotating-frame driven two-level model and a
  ten-state ground/excited nuclear-spin model, integrated with SciPy.
- `ms_scipy.py`: default two-ion, single-mode, time-dependent
  spin-dependent-force evolution with explicit Fock-space truncation.
- `nuclear.py`, `ms_gate.py`: optional QuTiP implementations of those models.
- `readout.py`: Poisson threshold errors, Wilson confidence intervals and
  seeded Monte Carlo count sampling.
- `errors.py`: sampled amplitude, detuning and dephasing errors with
  single-qubit process-fidelity summaries.

## Important modeling limits

The ten-state model is a nuclear-spin-only approximation. It is not a full
Th3+ electronic-structure, hyperfine, Zeeman, quadrupole, or optical-cycle
model. Nuclear sublevels alone cannot establish that an optical readout
transition is perfectly dark: that requires the coupled electronic and
hyperfine levels, selection rules, field geometry, polarization, and
branching ratios.

The motional gate model is a Lamb-Dicke, one-mode interaction-picture
diagnostic. Converge the Fock cutoff and time step, then add measured mode
frequencies, heating, spectator modes, optical phase noise, transport, and
calibrated pulse envelopes before interpreting results as hardware
predictions.

The SciPy motional model currently assumes the motional ground state (nbar=0);
it raises an explicit error for nonzero thermal occupation. The optional
QuTiP model supports a thermal initial state, but needs separate validation.

## Validation and example outputs

The test suite checks the NumPy/SciPy dynamics, checks the optional QuTiP
dynamics when QuTiP is importable, compares the two motional solvers, and
exercises the end-to-end command-line workflow. Example output files are in
`examples/run-results/`. They are simulations under the stated assumptions,
not experimental measurements or a validated device specification.
