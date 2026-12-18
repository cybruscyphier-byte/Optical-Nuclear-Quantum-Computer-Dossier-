# Simulation Proof & Benchmarking Plan

**Module:** 05_Simulations_and_Pulse_Engineering  
**Document:** Tomorrow_Simulation_Proof_and_Benchmarking_Plan.md  
**Scope:** Simulation Harness, Numerical Methods, Noise Models, and Expected Convergence Data for DARPA Review

---

## 1. Overview & Objectives

The simulation campaign will quantitatively assess whether the $^{229}\text{Th}^{3+}$ nuclear processor meets the proposed fault-tolerance threshold ($\text{Infidelity} < 10^{-4}$) under realistic experimental noise sources.

---

## 2. Six Target Simulation Benchmarks

### Benchmark 1: Laser Rabi Amplitude Jitter & BB1 Composite Pulse Protection
- **Physics Model:** VUV laser intensity fluctuations $\delta I / I$ generate Rabi frequency errors $\Omega(t) = \Omega_0 (1 + \epsilon)$, where $\epsilon \sim \mathcal{N}(0, \sigma_{\text{amp}}^2)$.
- **ODE System:** Integrate the time-dependent Schrödinger equation:
  $$i\hbar \frac{d}{dt}|\psi(t)\rangle = \frac{\hbar \Omega_0 (1+\epsilon)}{2} \left[ \cos\phi \, \hat{\sigma}_x + \sin\phi \, \hat{\sigma}_y \right] |\psi(t)\rangle$$
- **Verification Criterion:**
  - For uncompensated pulses: Infidelity $r \propto \mathcal{O}(\epsilon^2)$.
  - For the 4-pulse **BB1 sequence** ($R_{\phi_1}(\pi) R_{\phi_2}(2\pi) R_{\phi_1}(\pi) R_\phi(\theta)$): Infidelity drops to $r_{\text{BB1}} \propto \mathcal{O}(\epsilon^4) < 10^{-5}$ even with $3\%$ amplitude noise!

### Benchmark 2: Laser Phase Noise & Frequency Drift (Cavity Linewidth Bounding)
- **Physics Model:** Frequency drift $\Delta(t) = \omega_{\text{laser}}(t) - \omega_0$ modeled as Ornstein-Uhlenbeck phase noise with power spectral density $S_\phi(f) = \frac{\Delta \nu_{\text{laser}}}{\pi f^2}$.
- **Verification Criterion:** Quantify Ramsey fringe visibility decay $V(\tau) = \exp(-(\tau / T_2^*)^2)$. Prove that a Pound-Drever-Hall (PDH) cavity lock with linewidth $\Delta \nu \le 10\text{ Hz}$ guarantees $T_2^* > 10\text{ seconds}$.

### Benchmark 3: Ion Trap Motional Heating in Paul Trap (4.2 K)
- **Physics Model:** Anomalous electric field noise on gold electrodes causes motional heating $\frac{d\langle n \rangle}{dt}$ on the stretch mode ($\nu_{\text{stretch}} = 2.08\text{ MHz}$).
- **Verification Criterion:** Simulate Mølmer–Sørensen gate fidelity drop:
  $$\mathcal{F}_{\text{MS}}(\bar{n}) \approx 1 - \pi \eta^2 \left( \bar{n} + \frac{1}{2} \right) \frac{\Gamma_{\text{heat}}}{\delta}$$
  Prove that at $4.2\text{ K}$ with $R_q < 2.5\text{ nm}$ gold electrodes, heating rate $\dot{\bar{n}} < 5\text{ phonons/s}$, maintaining $\mathcal{F}_{\text{MS}} \ge 99.92\%$.

### Benchmark 4: QND Readout Dark-State Shelf Lifetime (Off-Resonant Depumping)
- **Physics Model:** The $690.3\text{ nm}$ readout laser is detuned by $520\text{ MHz}$ from the dark state $|1\rangle$.
- **Verification Criterion:** Solve the 8-level optical Bloch equations for the $5f_{5/2}$ hyperfine manifold. Prove that during a $1.0\text{ ms}$ interrogation window, the probability of an off-resonant photon scatter inducing an unintended state flip $|1\rangle \to |0\rangle$ is $< 1.5 \times 10^{-4}$.

### Benchmark 5: Quantum State Tomography (QST) of Bell State $|\Phi^+\rangle$
- **Physics Model:** Generate noisy density matrix $\rho_{\text{actual}}$ via simulated imperfect gates. Simulate 16 projective Pauli measurement sets ($\hat{\sigma}_i \otimes \hat{\sigma}_j$) with Poissonian projection noise over $N = 1,000$ shots per setting.
- **Verification Criterion:** Reconstruct $\rho_{\text{recon}}$ via Maximum Likelihood Estimation (MLE) and prove reconstructed fidelity $\mathcal{F} = \langle \Phi^+ | \rho_{\text{recon}} | \Phi^+ \rangle \ge 99.9\%$.

### Benchmark 6: Real-Time Stabilizer Parity Cycle (Steane [[7,1,3]] Code)
- **Physics Model:** 7 data nuclear qubits $+ 3$ ancilla nuclear qubits.
- **Verification Criterion:** Simulate extraction of $X$ and $Z$ syndrome parities using CNOT ladders to ancillae, followed by QND readout and simulated FPGA feedback correction within $< 1\,\mu\text{s}$.
