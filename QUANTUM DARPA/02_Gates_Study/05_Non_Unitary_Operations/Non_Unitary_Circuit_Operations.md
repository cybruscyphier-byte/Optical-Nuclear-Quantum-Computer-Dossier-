# Non-Unitary Circuit Operations in $^{229}\text{Th}$ Processors

**Module:** 02_Gates_Study / 05_Non_Unitary_Operations  
**Document:** Non_Unitary_Circuit_Operations.md  
**Scope:** Quantum Measurement Theory, State Initialization / Reset, and Compiler Barriers

---

## 1. Mathematical Formalism of Non-Unitary Operations

Unlike reversible unitary gates ($U^\dagger U = I$), state initialization, measurement, and reset map pure states to mixed states or project Hilbert spaces into lower-dimensional subspaces via open-quantum-system dynamics:

$$\rho \to \mathcal{E}(\rho) = \sum_k M_k \rho M_k^\dagger, \quad \sum_k M_k^\dagger M_k = I$$

---

## 2. Exhaustive Catalog of Non-Unitary Primitives

### 2.1 Quantum Measurement (QND Nuclear Readout)

#### The Physics Hurdle:
A major challenge of nuclear qubits is that the nuclear isomer transition emits only **one photon every few thousand seconds** ($\tau \sim 10^3 - 10^4\text{ s}$). Direct optical detection of single nuclear decays would take hours and is entirely destructive.

#### The Solution: Hyperfine Electron-Cycling (Quantum Non-Demolition / QND)
In $^{229}\text{Th}^{3+}$ ions, the valence electron shell ($5f^1$) possesses strong optical dipole transitions (e.g., $5f_{5/2} \leftrightarrow 6d_{3/2}$ at $\sim 690\text{ nm}$ or $7s_{1/2} \leftrightarrow 7p_{1/2}$) with scattering rates of **$\Gamma_{\text{elec}} \sim 10^7\text{ photons/second}$**.

```
Electronic State:
|e, bright>  <=================>  (Scatters 10^7 photons/sec)
     ^         Laser at nu_0
     |
|g, 0_nuclear> ----------------- Nuclear State |0> (Fluoresces Bright)

----------------------------------------------------------------------

|e, dark>
     x         (Laser at nu_0 is OFF RESONANCE due to Delta_HFS)
     |
|g, 1_nuclear> ----------------- Nuclear State |1> (Completely Dark)
```

1. **State-Dependent Hyperfine Detuning:**
   Because the nuclear spin and magnetic moments differ between $|0\rangle$ and $|1\rangle$, the hyperfine splitting of the electronic transition is shifted by:
   $$\Delta \nu_{\text{HFS}} = A_e \Delta m_I \gg \Gamma_{\text{natural}}$$
2. **Detection:**
   A probe laser is tuned to resonance with the electronic transition of state $|0\rangle$.
   - If the nucleus is in $|0\rangle$: The ion scatters $\sim 10^4$ fluorescence photons into the detector in $1\text{ ms}$ (**Bright / Logic 0**).
   - If the nucleus is in $|1\rangle$: The laser is far detuned; zero photons are scattered (**Dark / Logic 1**).
3. **Projective Collapse:**
   The measurement operators are:
   $$\hat{M}_0 = |0\rangle\langle 0| \otimes I_{\text{elec}}, \quad \hat{M}_1 = |1\rangle\langle 1| \otimes I_{\text{elec}}$$
   Achieves single-shot readout fidelity **$\mathcal{F}_{\text{meas}} > 99.9\%$** without ionizing or disturbing the nuclear core.

---

### 2.2 Quantum Reset (State Preparation / Re-initialization)

#### Mathematical Operator:
$$\mathcal{E}_{\text{reset}}(\rho) = |0\rangle\langle 0| \cdot \text{Tr}(\rho) = |0\rangle\langle 0|$$
Forces any arbitrary quantum state $|\psi\rangle = \alpha |0\rangle + \beta |1\rangle$ (or density matrix $\rho$) back into the pristine fiducial ground state $|0\rangle$.

#### Physical Implementation via Hyperfine Optical Pumping:
1. An auxiliary laser drives the electronic shell while simultaneously exciting the nuclear spin sublevels ($m_I \ne +1/2$) to an excited intermediate state.
2. Selection rules allow spontaneous decay only toward the target nuclear ground sub-level $|I_g = 5/2, m_I = +1/2\rangle$.
3. Once in $|0\rangle$, the atom is decoupled from the pumping laser ("dark state trap").
4. Complete initialization occurs in **$\tau_{\text{reset}} < 100\,\mu\text{s}$** with state purity **$\mathcal{P} > 99.95\%$**.

---

### 2.3 Compiler Barriers (`barrier`)

#### Definition:
A non-executable software and hardware directive in quantum circuit scheduling (e.g., in OpenQASM / Cirq):
```qasm
barrier q[0], q[1], q[2];
```

#### Multi-Tier Purpose in $^{229}\text{Th}$ Processors:
1. **Compilation Boundary:** Prohibits classical circuit transpilers and peephole optimizers from combining or commuting gates across the barrier line.
2. **Hardware Phase Synchronization:** Enforces an explicit wait condition where all local oscillator (LO) phase accumulators and RF waveform generators resynchronize.
3. **Crosstalk & Stark Shift Isolation:** Ensures that fast single-qubit gates on neighboring ions do not overlap in time with sensitive multi-qubit entangling gates, eliminating laser-induced AC Stark shifts and acoustic cross-talk in the ion chain.
