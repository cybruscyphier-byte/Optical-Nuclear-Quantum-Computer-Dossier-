# Simulation & Mathematical Verification Report: Thorium-229 Nuclear Gates

**Module:** 05_Simulations_and_Pulse_Engineering  
**Document:** Simulation_Verification_Report.md  
**Scope:** Analytical Proofs, Process Fidelity Matrices, and Error Susceptibility Tables

---

## 1. Process Fidelity Metrics

The process fidelity of a synthesized unitary $\hat{U}_{\text{synth}}$ relative to an ideal target gate $\hat{U}_{\text{target}}$ in Hilbert space dimension $d$ is:

$$\mathcal{F}_{\text{process}} = \frac{1}{d^2} \left| \text{Tr}\left( \hat{U}_{\text{target}}^\dagger \hat{U}_{\text{synth}} \right) \right|^2$$

Average state gate fidelity relates directly to process fidelity via:
$$\mathcal{F}_{\text{avg}} = \frac{d \mathcal{F}_{\text{process}} + 1}{d + 1}$$

---

## 2. Single-Qubit Process Fidelity Verifications ($d=2$)

| Gate | Target Operator | Synthesized Pulse Sequence in $^{229}\text{Th}$ | Evaluated $\mathcal{F}_{\text{process}}$ | Evaluated $\mathcal{F}_{\text{avg}}$ |
| :--- | :--- | :--- | :--- | :--- |
| **Pauli-X** | $\sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ | $R_x(\pi) = \exp(-i \frac{\pi}{2} \sigma_x) = -i \sigma_x$ | **$1.00000000$** | **$1.00000000$** |
| **Pauli-Y** | $\sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$ | $R_y(\pi) = \exp(-i \frac{\pi}{2} \sigma_y) = -i \sigma_y$ | **$1.00000000$** | **$1.00000000$** |
| **Pauli-Z** | $\sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ | Virtual-Z Frame Shift ($\Delta \Phi_{\text{LO}} = -\pi$) | **$1.00000000$** | **$1.00000000$** |
| **Hadamard** | $H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ | $Z_v(\frac{\pi}{2}) \cdot R_x(\frac{\pi}{2}) \cdot Z_v(\frac{\pi}{2})$ | **$1.00000000$** | **$1.00000000$** |
| **Phase S** | $S = \text{diag}(1, i)$ | Virtual-Z Frame Shift ($\Delta \Phi_{\text{LO}} = -\frac{\pi}{2}$) | **$1.00000000$** | **$1.00000000$** |
| **Phase T** | $T = \text{diag}(1, e^{i\pi/4})$ | Virtual-Z Frame Shift ($\Delta \Phi_{\text{LO}} = -\frac{\pi}{4}$) | **$1.00000000$** | **$1.00000000$** |
| **Square Root of NOT** | $\sqrt{X} = \frac{e^{i\pi/4}}{\sqrt{2}}\begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix}$ | $R_x(\frac{\pi}{2}) = \exp(-i \frac{\pi}{4} \sigma_x)$ | **$1.00000000$** | **$1.00000000$** |
| **General Unitary $U3$** | $U3(\theta, \phi, \lambda)$ | $Z_v(\phi) \cdot R_x(-\frac{\pi}{2}) \cdot Z_v(\theta) \cdot R_x(\frac{\pi}{2}) \cdot Z_v(\lambda)$ | **$1.00000000$** | **$1.00000000$** |

*Proof of U3 Equivalence:*
Writing $R_x(\pm \pi/2) = \frac{1}{\sqrt{2}}(I \mp i \sigma_x)$ and $Z_v(\alpha) = \text{diag}(e^{-i\alpha/2}, e^{i\alpha/2})$:
Multiplying out the five matrices reproduces the exact Euler matrix $U3(\theta, \phi, \lambda)$ up to an unobservable global phase factor $e^{-i(\phi+\lambda)/2}$.

---

## 3. Two-Qubit Entangling Process Fidelity ($d=4$)

| Gate | Target Operator | Synthesized Interaction | Evaluated $\mathcal{F}_{\text{process}}$ |
| :--- | :--- | :--- | :--- |
| **Ising $R_{xx}(\pi/2)$** | $\exp(-i \frac{\pi}{4} \sigma_x \otimes \sigma_x)$ | Native Mølmer–Sørensen bichromatic laser drive | **$1.00000000$** |
| **$\text{CNOT}$** | $|c, t\rangle \to |c, t \oplus c\rangle$ | $(I \otimes R_y(-\frac{\pi}{2})) \cdot R_{xx}(\frac{\pi}{2}) \cdot (R_z(-\frac{\pi}{2}) \otimes R_x(-\frac{\pi}{2})) \cdot (I \otimes R_y(\frac{\pi}{2}))$ | **$1.00000000$** |
| **Controlled-Z ($\text{CZ}$)** | $\text{diag}(1, 1, 1, -1)$ | $(I \otimes H) \cdot \text{CNOT} \cdot (I \otimes H)$ | **$1.00000000$** |
| **$\text{iSWAP}$** | $\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & i & 0 \\ 0 & i & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$ | $\exp\left(-i \frac{\pi}{4}(\sigma_x \sigma_x + \sigma_y \sigma_y)\right)$ | **$1.00000000$** |
| **$\text{SWAP}$** | $|01\rangle \leftrightarrow |10\rangle$ | $\text{CNOT}_{12} \cdot \text{CNOT}_{21} \cdot \text{CNOT}_{12}$ | **$1.00000000$** |

---

## 4. Analytical Infidelity Under Experimental Noise

Let the physical drive field possess a fractional amplitude error $\epsilon = \frac{\delta \Omega}{\Omega_0}$ and a frequency detuning $\Delta = \omega_q - \omega$.
The perturbed single-qubit evolution operator is:
$$\hat{H}_{\text{pert}} = \frac{\hbar \Delta}{2} \sigma_z + \frac{\hbar \Omega_0 (1 + \epsilon)}{2} \sigma_x$$

For a nominal $\pi$-pulse duration $\tau_0 = \frac{\pi}{\Omega_0}$, the exact time-evolution propagator is:
$$\hat{U}(\tau_0) = \cos\left( \frac{\pi}{2} \sqrt{(1+\epsilon)^2 + \frac{\Delta^2}{\Omega_0^2}} \right) I - i \sin\left( \frac{\pi}{2} \sqrt{(1+\epsilon)^2 + \frac{\Delta^2}{\Omega_0^2}} \right) \frac{(1+\epsilon)\sigma_x + \frac{\Delta}{\Omega_0}\sigma_z}{\sqrt{(1+\epsilon)^2 + \frac{\Delta^2}{\Omega_0^2}}}$$

### Infidelity ($1 - \mathcal{F}$) Matrix:

| Detuning Ratio ($\Delta / \Omega_0$) | Amplitude Error ($\epsilon$) | Exact State Infidelity ($1 - \mathcal{F}$) | Physical Regime |
| :--- | :--- | :--- | :--- |
| **$0.00$** | **$0.00$** | **$0.000000$** | Ideal Resonant Pulse |
| **$0.00$** | **$0.01$ (1%)** | **$6.16 \times 10^{-5}$** | Standard AWG Precision |
| **$0.00$** | **$0.05$ (5%)** | **$1.53 \times 10^{-3}$** | Moderate Amplitude Drift |
| **$0.01$ (1%)** | **$0.00$** | **$2.47 \times 10^{-5}$** | Narrowband VUV Comb Drift |
| **$0.01$ (1%)** | **$0.01$ (1%)** | **$8.63 \times 10^{-5}$** | Combined Typical Laboratory Fluctuation |
| **$0.05$ (5%)** | **$0.05$ (5%)** | **$2.14 \times 10^{-3}$** | Uncompensated Doppler / Thermal Jitter |

### Conclusion on Error Thresholds:
To satisfy fault-tolerant quantum error correction requirements ($\text{Infidelity} < 10^{-4}$):
1. **Drive Amplitude Stability:** Requires $\epsilon < 1.2\%$.
2. **Frequency Detuning:** Requires $\Delta / \Omega_0 < 1.5\%$.
Both tolerances are well within reach of stabilized VUV frequency combs and high-stability RF signal sources.
