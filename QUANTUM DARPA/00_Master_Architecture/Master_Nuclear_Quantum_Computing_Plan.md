# Master Architecture & Phased Research Plan: Thorium-229 Nuclear Quantum Computer

**Program Title:** Scalable Nuclear Quantum Information Processor Based on Thorium-229 ($^{229}\text{Th}$)  
**Target Agency:** Defense Advanced Research Projects Agency (DARPA)  
**Execution Strategy:** Step-by-Step Rigorous Mathematical Modeling, Hardware Physics Bounding, and Experimental Verification  
**Status:** Active Research Blueprint

---

## 1. Overall System Architecture

The $^{229}\text{Th}$ nuclear quantum computer replaces conventional fragile electronic-shell qubits with **nuclear-level degrees of freedom**. Because the nucleus is four to five orders of magnitude smaller than the electron shell ($r_{\text{nucl}} \sim 10^{-15}\text{ m}$ vs. $r_{\text{atom}} \sim 10^{-10}\text{ m}$), nuclear spin qubits are intrinsically shielded from ambient electric, magnetic, and thermal blackbody radiation (BBR) fluctuations.

```
       +-------------------------------------------------------+
       |               Classical Software Stack                |
       |  (Algorithms -> Compilers -> Pulse Level Transpiler)  |
       +-------------------------------------------------------+
                                  |
                                  v
       +-------------------------------------------------------+
       |             Control & Readout Hardware                |
       |  (FPGA Engines, Arbitrary Waveform Gens, VUV & RF)    |
       +-------------------------------------------------------+
                                  |
               +------------------+------------------+
               |                                     |
               v                                     v
+-------------------------------+   +-------------------------------+
|      Optical VUV Drive        |   |         RF / NMR Drive        |
|  (148 nm / 2020.4 THz Laser)  |   |    (Coherent Nuclear Spin)    |
+-------------------------------+   +-------------------------------+
               |                                     |
               +------------------+------------------+
                                  |
                                  v
       +-------------------------------------------------------+
       |               Thorium-229 Quantum Core                |
       |  (Trapped Ions in Paul Trap OR Solid-State Crystal)   |
       |                                                       |
       |   Ground State |g>: I = 5/2+  <===>  Isomer |m>: I = 3/2+|
       +-------------------------------------------------------+
```

---

## 2. Phased Step-by-Step Execution Plan

To ensure maximum academic rigor, mathematical proof, and experimental accuracy, our research executes in strict sequential stages:

### Phase 1: Foundational Physics & Qubit Encoding Definition (Immediate)
- Establish the physical qubit subspace: Ground nuclear spin manifold ($I = 5/2^+$) vs. Optical isomer manifold ($I = 3/2^+$).
- Formalize the system Hamiltonian including nuclear kinetic/potential, hyperfine interaction, crystal field / quadrupole splitting, and external drive terms.

### Phase 2: Quantum Gates Deep Study (In Progress)
- **Step 2.1:** Single-Qubit Gates (1 Qubit) — Analytical derivations, pulse Hamiltonians, Bloch trajectories, and fidelity proofs for $I, X, Y, Z, H, P(\phi), S, S^\dagger, T, T^\dagger, \sqrt{X}, R_x, R_y, R_z, U3$.
- **Step 2.2:** Double-Qubit Gates (2 Qubits) — Physical entangling mechanisms (Coulomb phononic bus in ion strings vs. nuclear dipole-dipole in solids), matrix representations, and gate syntheses for $\text{CNOT}, \text{CY}, \text{CZ}, \text{CH}, \text{CP}, \text{CR}, \text{SWAP}, \text{iSWAP}, \sqrt{\text{SWAP}}, \text{ECR}, R_{xx}/R_{yy}/R_{zz}, \text{Berkeley } B, \text{fSim}$.
- **Step 2.3:** Triple-Qubit Gates (3 Qubits) — Toffoli ($\text{CCX}$), Fredkin ($\text{CSWAP}$), $\text{CCZ}$, $\text{CCP}$, Peres, Deutsch $D(\theta)$.
- **Step 2.4:** Multi-Qubit Gates ($4+$ Qubits) — $C^n X, C^n Z, C^n U$, Global Mølmer–Sørensen ($\text{MS}$), Quantum Fourier Transform ($\text{QFT}$), Grover Diffusion.
- **Step 2.5:** Non-Unitary Circuit Operations — Quantum Non-Demolition (QND) measurement via electron cycling, projective state reset, compiler scheduling barriers.

### Phase 3: Hardware Materials & Physical Platform Engineering
- Trapped-ion platform ($^{229}\text{Th}^{3+}$ in cryogenic surface/blade Paul traps) vs. Solid-state platform ($^{229}\text{Th}$ doped in $\text{CaF}_2, \text{LiSrAlF}_6, \text{MgF}_2$).
- Radiation damage mitigation ($\alpha$-recoil), internal conversion (IC) suppression threshold verification ($E_{\text{gap}} > 8.36\text{ eV}$).

### Phase 4: Control & Readout Instrumentation
- Coherent continuous-wave (CW) and pulsed VUV 148 nm laser sources (harmonic generation in nonlinear fluorides / gas HHG).
- RF/microwave frequency synthesis and phase-coherent delivery.
- Quantum-classical interconnects (cryogenic attenuation, optical delivery windows, UHV feedthroughs).

### Phase 5: Pulse Simulations, Error Bounding & Noise Modeling
- Master equation numerical simulations ($\dot{\rho} = -\frac{i}{\hbar}[\hat{H}, \rho] + \mathcal{L}[\rho]$).
- Infidelity bounds: laser phase noise, Doppler broadening, crystal lattice phonon dephasing, Stark/Zeeman residuals.

### Phase 6: The Classical Software Stack
- Pulse-level compilation from OpenQASM / Qiskit / Cirq to calibrated $^{229}\text{Th}$ native Hamiltonian controls.
- Dynamic decoupling sequences (CPMG, XY8, WDD) integrated into the scheduling compiler.
