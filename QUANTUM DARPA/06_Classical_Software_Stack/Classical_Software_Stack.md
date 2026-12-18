# The Classical Software Stack for $^{229}\text{Th}$ Processors

**Module:** 06_Classical_Software_Stack  
**Document:** Classical_Software_Stack.md  
**Scope:** Quantum Compilers, Pulse-Level Transpilation, Virtual Frame Tracking, and Host Runtimes

---

## 1. Multi-Layer Software Architecture

The $^{229}\text{Th}$ nuclear quantum processor relies on a deeply integrated classical computing hierarchy to map abstract gate algorithms down to physical RF and VUV pulses:

```
[Level 4: High-Level Algorithm]
  |  - Quantum Algorithms (Shor's, Grover, VQE, QFT, Phase Estimation)
  |  - Frameworks: Qiskit, Cirq, OpenQASM 3.0, Pennylane
  v
[Level 3: Intermediate Representation & Optimization]
  |  - Circuit Synthesis & DAG (Directed Acyclic Graph) Transformation
  |  - Commutation Analysis & Peephole Optimization
  |  - Mapping to 1-qubit & 2-qubit Universal Basis {U3, CNOT, MS}
  v
[Level 2: Pulse-Level Transpiler & Scheduler]
  |  - Decomposition into Native Basis: {SX, Virtual-Z, Native Ising Rxx}
  |  - Virtual-Z Phase Frame Tracking (Zero-duration Z-gates)
  |  - Dynamical Decoupling Insertion (CPMG / XY8 during Idle gaps)
  |  - DRAG (Derivative Removal by Adiabatic Gate) Pulse Shaping
  v
[Level 1: Real-Time Host Hardware Controller]
  |  - Classical Host CPU/GPU (Job Scheduling, Calibration Loops)
  |  - FPGA Firmware (Instruction Fetch, Microcode Execution)
  |  - Direct Digital Synthesizer (DDS) & AWG Waveform Streaming
  v
[Level 0: Physical Nuclear Quantum Core]
```

---

## 2. Quantum Compilers & Pulse Transpilation

### 2.1 The Native Nuclear Gate Set
The compiler targets the physical native gate alphabet of $^{229}\text{Th}$:
$$\mathcal{G}_{\text{native}} = \left\{ \sqrt{X} \; (\text{SX}), \;\; Z_{\text{virtual}}(\theta), \;\; \text{MS}_2\left(\frac{\pi}{2}\right) \text{ or } R_{xx}\left(\frac{\pi}{2}\right) \right\}$$

### 2.2 Algorithmic Transpilation Rules
1. **Any Single-Qubit Gate $U \in SU(2)$:**
   Compiles into **at most 2 physical SX pulses** and **3 Virtual-Z frame updates**:
   $$U(\theta, \phi, \lambda) \to Z_v(\phi) \cdot \text{SX} \cdot Z_v(\theta) \cdot \text{SX}^\dagger \cdot Z_v(\lambda)$$
2. **Virtual-Z Optimization:**
   The compiler eliminates physical Z rotations entirely. Every $Z(\theta)$ gate simply advances or retards the digital phase accumulator $\Phi_{\text{LO}}$ of the RF/VUV signal generator:
   $$\Phi_{\text{LO}}(t^+) = \Phi_{\text{LO}}(t^-) - \theta$$
   *Latency:* $0\text{ ns}$. *Gate Infidelity:* $0.000\%$.

---

## 3. Dynamical Decoupling in the Compiler Pipeline

Because the nuclear ground state has coherence times ($T_2$) extending from minutes to hours, idle qubits can be refocused against residual nuclear dipolar dephasing via compiler-injected **dynamical decoupling (DD)** sequences:
- Whenever an identity gate or idle wait $\tau_{\text{idle}} > \tau_{\text{threshold}}$ is detected between barriers, the scheduler replaces the idle time with an equidistant **XY8 sequence**:
  $$[ \tau - X - 2\tau - Y - 2\tau - X - 2\tau - Y - 2\tau - Y - 2\tau - X - 2\tau - Y - 2\tau - X - \tau ]$$
  This cancels low-frequency magnetic fluctuations and suppresses superhyperfine noise from surrounding lattice spins.

---

## 4. Classical Host Controllers & Runtime Calibration

### 4.1 Co-Processor Hardware
- **Host System:** High-throughput multicore CPU paired with GPU coprocessors for real-time tomography and randomized benchmarking data analysis.
- **Micro-Controller Engine:** Ultra-low-latency FPGA boards (e.g., Xilinx RFSoC) running bare-metal state machines to evaluate measurement outcomes and perform feedback branch branching within $< 1\,\mu\text{s}$ (essential for quantum error correction).

### 4.2 Automated Hardware Calibration Routines
The classical software continuously runs autonomous closed-loop calibration:
1. **Rabi Frequency Calibrator:** Sweeps pulse durations to lock $\pi$ and $\pi/2$ pulse times.
2. **Ramsey Dephasing Tracker:** Measures Larmor precession drift to adjust magnetic bias fields and lock LO frequencies.
3. **All-XY Sequence Benchmark:** Detects pulse errors (detuning, amplitude, distortion) across 21 standard pulse pairs to isolate systematic hardware drifts.
