# Entanglement Physics, Generation Protocols, & Verification in $^{229}\text{Th}$

**Module:** 02_Gates_Study / 02_Double_Qubit_Gates  
**Document:** Entanglement_Physics_and_Verification.md  
**Scope:** Two-Qubit and Multi-Qubit Nuclear Entanglement, Motional Sidebands, Bell States, and CHSH Inequality Proofs

---

## 1. The Physics of Entangling Shielded Nuclei

Because the $^{229}\text{Th}$ nucleus is shielded by inner electron shells and has a tiny nuclear magnetic moment ($\mu_N \approx \mu_B / 1836$), two distant nuclei do not interact strongly through direct magnetic dipole forces in free space. 

To entangle two or more $^{229}\text{Th}$ nuclei with high fidelity, we use two physical architectures:

```
Platform 1: Trapped Ion Chains (229Th 3+)
   Ion 1 (Nucleus 1) <=================> Collective Motion <=================> Ion 2 (Nucleus 2)
                           (Shared Quantized Phonon Bus in Paul Trap)
   * Mechanism: Bichromatic Raman/VUV laser drives motional sidebands (Mølmer-Sørensen).
   * Result: Infinite-range, high-fidelity geometric phase entanglement.

Platform 2: Solid-State Crystal Lattice (CaF2:229Th)
   Nucleus 1 (|0> -> |1>)  --[Delta Q, Delta mu]-->  Electric Field Gradient Shifts at Nucleus 2
   * Mechanism: Nuclear Isomer Quadrupole & Dipole Blockade.
   * Result: High-density, nearest-neighbor native Controlled-Z (CZ) entanglement.
```

---

## 2. Platform 1: The Phonon-Mediated Mølmer–Sørensen Interaction

In an RF Paul trap, $N$ triply-ionized $^{229}\text{Th}^{3+}$ ions align in a 1D Coulomb crystal. Their mutual Coulomb repulsion couples their physical motion into quantized normal vibrational modes (phonons) of frequency $\nu_m$.

### 2.1 The Motional Hamiltonian
The quantized motional mode along the trap axis is described by annihilation and creation operators $\hat{a}, \hat{a}^\dagger$:
$$\hat{H}_{\text{motion}} = \hbar \nu_m \left( \hat{a}^\dagger \hat{a} + \frac{1}{2} \right)$$

### 2.2 Bichromatic Sideband Driving
We illuminate both ions simultaneously with a bichromatic laser field detuned symmetrically around the qubit resonance $\omega_0$ by detuning $\delta$ near the motional sideband:
$$\omega_{\text{laser}, 1} = \omega_0 + (\nu_m - \delta), \quad \omega_{\text{laser}, 2} = \omega_0 - (\nu_m - \delta)$$

In the interaction picture with respect to $\hat{H}_0 + \hat{H}_{\text{motion}}$, the interaction Hamiltonian is:
$$\hat{H}_{\text{int}}(t) = \hbar \Omega \sum_{j=1}^2 \hat{\sigma}_{jx} \left( \eta_j \hat{a} e^{-i \delta t} + \eta_j^* \hat{a}^\dagger e^{i \delta t} \right)$$
where $\eta_j = \Delta k \sqrt{\frac{\hbar}{2 M \nu_m}}$ is the **Lamb-Dicke parameter**, $\Delta k$ is the laser wavevector transfer, and $M$ is the mass of the $^{229}\text{Th}$ ion ($M \approx 229\text{ amu}$).

### 2.3 Evolution Operator & Geometric Phase
The Magnus expansion integrates this Hamiltonian into:
$$\hat{U}(\tau) = \exp\left( -i \sum_{j=1}^2 \left( \alpha_j(\tau) \hat{a}^\dagger - \alpha_j^*(\tau) \hat{a} \right) \hat{\sigma}_{jx} - i \Phi(\tau) \hat{\sigma}_{1x} \hat{\sigma}_{2x} \right)$$

1. **Phase-Space Loop Closure:** By setting the gate time to $\tau_{\text{gate}} = \frac{2\pi}{\delta}$, the displacement $\alpha_j(\tau_{\text{gate}}) = 0$. The ions' physical motion disentangles completely from their spin states!
2. **Pure Spin Entanglement:** The enclosed loop area in phase space produces an exact geometric phase:
   $$\Phi(\tau_{\text{gate}}) = \frac{\eta_1 \eta_2 \Omega^2}{\delta} \tau_{\text{gate}} = \frac{\pi}{4}$$
   The resulting unitary propagator is the native **Ising gate**:
   $$\hat{U}_{\text{MS}}\left(\frac{\pi}{2}\right) = \exp\left( -i \frac{\pi}{4} \hat{\sigma}_{1x} \hat{\sigma}_{2x} \right) = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 0 & 0 & -i \\ 0 & 1 & -i & 0 \\ 0 & -i & 1 & 0 \\ -i & 0 & 0 & 1 \end{pmatrix}$$

---

## 3. Platform 2: Nuclear Isomer Blockade in Crystals ($\text{CaF}_2$)

In a fluoride crystal, when nucleus 1 is promoted to the isomer $|1\rangle$, its nuclear moments change:
$$\Delta Q = Q_m - Q_g = 1.8\text{ eb} - 3.15\text{ eb} = -1.35\text{ eb}$$
$$\Delta \mu = \mu_m - \mu_g = -0.07\mu_N - (+0.46\mu_N) = -0.53\mu_N$$

This abrupt change alters the local electric field gradient and magnetic dipolar field at neighboring nucleus 2 (at distance $r \approx 1\text{ nm}$), shifting its transition frequency by:
$$\Delta \omega_{\text{block}} = \frac{e \Delta Q \cdot \Delta V_{zz}}{\hbar} + \frac{\mu_0 \Delta \mu \cdot \mu_2}{4\pi \hbar r^3} \approx 2\pi \times (50\text{ kHz} - 2\text{ MHz})$$

### The Controlled-Z ($\text{CZ}$) Protocol:
1. Apply a $2\pi$ laser pulse to nucleus 2 at its unperturbed resonance frequency $\omega_0$.
2. If nucleus 1 is in $|0\rangle$, nucleus 2 is on resonance, undergoes a full $2\pi$ rotation, and acquires a geometric sign flip ($e^{i\pi} = -1$).
3. If nucleus 1 is in $|1\rangle$, nucleus 2 is detuned by $\Delta \omega_{\text{block}} \gg \Omega_{\text{laser}}$, receives no excitation, and acquires phase $0$.
4. This directly synthesizes the canonical **Controlled-Z gate**:
   $$\text{CZ} = |00\rangle\langle 00| + |01\rangle\langle 01| + |10\rangle\langle 10| - |11\rangle\langle 11|$$

---

## 4. Synthesis Protocols for All 4 Bell States

Starting from the fiducial initialized ground state $|00\rangle$:

```
Circuit 1: Maximally Entangled Bell State |Phi+>
q0: --[ H ]----*----  ===>  |Phi+> = (|00> + |11>) / sqrt(2)
               |
q1: ----------(X)---

Native Mølmer-Sørensen Synthesis (No CNOT required):
|Phi+> = exp(i pi/4) * (R_y(-pi/2) (x) R_y(-pi/2)) * U_MS(pi/2) * |00>
```

### Full Bell State Catalog & Pulse Sequences:

| Bell State | Mathematical Wavefunction | Pulse Sequence Construction from $|00\rangle$ | Parity Signature $\langle \hat{\sigma}_{1z} \hat{\sigma}_{2z} \rangle$ |
| :--- | :--- | :--- | :--- |
| **$|\Phi^+\rangle$** | $\frac{|00\rangle + |11\rangle}{\sqrt{2}}$ | $\text{CNOT} \cdot (H \otimes I) |00\rangle$ | **$+1$** (Even Parity) |
| **$|\Phi^-\rangle$** | $\frac{|00\rangle - |11\rangle}{\sqrt{2}}$ | $(Z \otimes I) \cdot |\Phi^+\rangle = \text{CNOT} \cdot (H Z \otimes I) |00\rangle$ | **$+1$** (Even Parity) |
| **$|\Psi^+\rangle$** | $\frac{|01\rangle + |10\rangle}{\sqrt{2}}$ | $(X \otimes I) \cdot |\Phi^+\rangle = \text{CNOT} \cdot (H \otimes X) |00\rangle$ | **$-1$** (Odd Parity) |
| **$|\Psi^-\rangle$** | $\frac{|01\rangle - |10\rangle}{\sqrt{2}}$ | $(Z X \otimes I) \cdot |\Phi^+\rangle$ (Singlet State) | **$-1$** (Odd Parity) |

---

## 5. Experimental Verification: Bell Inequality & Entanglement Witness

To conclusively prove that two $^{229}\text{Th}$ nuclei are genuinely quantum entangled (and not correlated classically), we run two verification protocols:

### 5.1 The Clauser-Horne-Shimony-Holt (CHSH) Bell Inequality
We measure the two nuclei along two pairs of rotated measurement axes:
- **Qubit 1 Settings:** $A = \hat{\sigma}_z$, $A' = \hat{\sigma}_x$
- **Qubit 2 Settings:** $B = \frac{\hat{\sigma}_z + \hat{\sigma}_x}{\sqrt{2}}$, $B' = \frac{\hat{\sigma}_z - \hat{\sigma}_x}{\sqrt{2}}$

The quantum correlation coefficient is:
$$E(A, B) = \frac{N_{++} + N_{--} - N_{+-} - N_{-+}}{N_{\text{total}}}$$

The CHSH test parameter is constructed as:
$$\mathcal{S}_{\text{CHSH}} = \left| E(A, B) - E(A, B') + E(A', B) + E(A', B') \right|$$

* **Classical Local Hidden Variable Limit:** $\mathcal{S}_{\text{CHSH}} \le \mathbf{2.000}$
* **Quantum Mechanical Prediction for $|\Phi^+\rangle$:**
  $$E(A, B) = \frac{1}{\sqrt{2}}, \quad E(A, B') = -\frac{1}{\sqrt{2}}, \quad E(A', B) = \frac{1}{\sqrt{2}}, \quad E(A', B') = \frac{1}{\sqrt{2}}$$
  $$\mathcal{S}_{\text{quantum}} = \left| \frac{1}{\sqrt{2}} - \left(-\frac{1}{\sqrt{2}}\right) + \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} \right| = \frac{4}{\sqrt{2}} = \mathbf{2\sqrt{2}} \approx \mathbf{2.8284}$$

**Verification Criterion:** Measuring $\mathcal{S} > 2.0$ by $> 10$ standard deviations mathematically refutes all local realistic classical theories, verifying non-local nuclear entanglement.

### 5.2 The Entanglement Witness Operator ($\hat{\mathcal{W}}$)
For the target Bell state $|\Phi^+\rangle$, the optimal witness operator is:
$$\hat{\mathcal{W}} = \frac{1}{2}\hat{I} - |\Phi^+\rangle\langle\Phi^+| = \frac{1}{4} \left( \hat{I} - \hat{\sigma}_{1x}\hat{\sigma}_{2x} + \hat{\sigma}_{1y}\hat{\sigma}_{2y} - \hat{\sigma}_{1z}\hat{\sigma}_{2z} \right)$$

- For any separable (unentangled) state $\rho_{\text{sep}}$: $\text{Tr}(\hat{\mathcal{W}} \rho_{\text{sep}}) \ge 0$.
- For our entangled nuclear state $|\Phi^+\rangle$:
  $$\langle \Phi^+ | \hat{\mathcal{W}} | \Phi^+ \rangle = \frac{1}{2} - 1 = -\mathbf{0.500}$$
- State fidelity is directly extracted as:
  $$\mathcal{F} = \langle \Phi^+ | \rho | \Phi^+ \rangle = \frac{1}{2} - \text{Tr}(\hat{\mathcal{W}} \rho)$$
  Any measurement yielding a negative expectation value $\langle \hat{\mathcal{W}} \rangle < 0$ guarantees that entanglement is present.
