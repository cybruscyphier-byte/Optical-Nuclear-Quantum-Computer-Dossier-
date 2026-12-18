# Data Provenance and Scientific Status

The supplied 229Th3+ parameter block is the numerical source for ion mass,
charge, clock frequency, trap frequencies, RF/DC values, heating, linewidth,
RIN, micromotion, readout, coherence, crosstalk and transport targets.

Engineering targets are not represented as measured hardware. The physical
measured hardware count is zero until a live trap testbed produces recorded,
uncertainty-qualified data.

NumPy/SciPy provide deterministic calculations. LAMMPS, Qiskit, Aer, QuTiP,
QuantumOptics.jl and GRASP provide package and scientific-tool checks. No package
execution converts a target or simulation result into a physical measurement.
