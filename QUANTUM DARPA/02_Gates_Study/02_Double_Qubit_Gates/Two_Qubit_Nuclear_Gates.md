# Two-Qubit Entangling Gates for $^{229}\text{Th}$ Nuclear Processors

**Module:** 02_Gates_Study / 02_Double_Qubit_Gates  
**Document:** Two_Qubit_Nuclear_Gates.md  
**Scope:** Entanglement Physics, Matrix Representations, Native Couplers, and Gate Decompositions

---

## 1. Physical Entanglement Mechanisms in $^{229}\text{Th}$

Because the nucleus is deeply shielded, direct interaction between two distant nuclear spins is weak. Entanglement is generated through two physical pathways:

### Mechanism A: Phonon-Mediated Mølmer–Sørensen Interaction (Trapped $^{229}\text{Th}^{3+}$ Ions)
In a linear Paul trap, Thorium ions form a Coulomb crystal. The collective quantized motional modes (phonons) act as an information bus. 
A bichromatic laser field detuned from the motional sideband excites the ions into state-dependent trajectories in phase space. When the trajectory encloses a closed geometric loop of area $\mathcal{A}$, the motional state disentangles, leaving pure nuclear/electronic spin entanglement:

$$\hat{H}_{\text{MS}} = \hbar J_{ij} \, \hat{\sigma}_{ix} \hat{\sigma}_{jx}$$

This native Ising interaction directly synthesizes $R_{xx}(\theta)$, which is locally equivalent to CNOT.

### Mechanism B: Isomer-Excitation Dipole Blockade (Solid-State $^{229}\text{Th}$ Doped Crystals)
In a solid-state host ($\text{CaF}_2$), two proximate $^{229}\text{Th}$ nuclei (separation $r \lesssim 1 - 2\text{ nm}$) interact via electric quadrupole and magnetic dipole coupling.
When nucleus 1 is excited from ground $|g\rangle$ ($I=5/2, \mu_g=+0.46\mu_N, Q_g=+3.15\text{ eb}$) to isomer $|m\rangle$ ($I=3/2, \mu_m=-0.07\mu_N, Q_m=+1.8\text{ eb}$), the local electric field gradient and magnetic field at nucleus 2 shift dramatically.
This creates an **excitation blockade shift $\Delta E_{\text{block}}$**:
$$\Delta \omega_2 = \frac{\Delta E_{\text{block}}}{\hbar}$$
Driving nucleus 2 on its unperturbed resonance will only succeed if nucleus 1 is in $|0\rangle$, realizing an instantaneous **Controlled-Phase (CZ)** or **CNOT** gate.

---

## 2. Exhaustive Two-Qubit Gate Catalog

We operate in the ordered 2-qubit computational basis: $\{|00\rangle, |01\rangle, |10\rangle, |11\rangle\}$.

### 2.1 Controlled-NOT Gate ($\text{CNOT}$ / $\text{CX}$)
* **Matrix Representation:**
  $$\text{CNOT} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$
* **Mathematical Action:** $|c, t\rangle \to |c, t \oplus c\rangle$. Target qubit flips if and only if control qubit is $|1\rangle$.
* **Properties:** $\text{CNOT}^\dagger = \text{CNOT}$, $\det(\text{CNOT}) = -1$, $\text{Tr}(\text{CNOT}) = 2$.
* **Native Synthesis via Ising Interaction ($R_{xx}$):**
  $$\text{CNOT} = (I \otimes R_y(-\pi/2)) \cdot R_{xx}(\pi/2) \cdot (R_z(-\pi/2) \otimes R_x(-\pi/2)) \cdot (I \otimes R_y(\pi/2))$$
  Or using a Controlled-Z ($\text{CZ}$) core:
  $$\text{CNOT} = (I \otimes H) \cdot \text{CZ} \cdot (I \otimes H)$$

---

### 2.2 Controlled-Y Gate ($\text{CY}$)
* **Matrix Representation:**
  $$\text{CY} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & -i \\ 0 & 0 & i & 0 \end{pmatrix}$$
* **Mathematical Action:** Applies Pauli-$Y$ to the target if control is $|1\rangle$.
* **Decomposition:**
  $$\text{CY} = (I \otimes S) \cdot \text{CNOT} \cdot (I \otimes S^\dagger)$$

---

### 2.3 Controlled-Z Gate ($\text{CZ}$)
* **Matrix Representation:**
  $$\text{CZ} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & -1 \end{pmatrix} = \text{diag}(1, 1, 1, -1)$$
* **Mathematical Action:** Inverts the phase of $|11\rangle$; fully symmetric between control and target ($\text{CZ}_{12} = \text{CZ}_{21}$).
* **Native Solid-State Implementation:** Native to the isomer blockade interaction—accumulating a geometric $\pi$ phase when both nuclei occupy the excited state manifold.

---

### 2.4 Controlled-Hadamard Gate ($\text{CH}$)
* **Matrix Representation:**
  $$\text{CH} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & \frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} \\ 0 & 0 & \frac{1}{\sqrt{2}} & -\frac{1}{\sqrt{2}} \end{pmatrix}$$
* **Decomposition into CNOT & Single-Qubit Rotations:**
  $$\text{CH} = (I \otimes R_y(\pi/4)) \cdot \text{CNOT} \cdot (I \otimes R_y(-\pi/4))$$

---

### 2.5 Controlled-Phase Gate ($\text{CP}(\phi)$ / $\text{CU1}$)
* **Matrix Representation:**
  $$\text{CP}(\phi) = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & e^{i\phi} \end{pmatrix}$$
* **Circuit Identity:**
  $$\text{CP}(\phi) = (I \otimes P(\phi/2)) \cdot \text{CNOT} \cdot (I \otimes P(-\phi/2)) \cdot \text{CNOT} \cdot (P(\phi/2) \otimes I)$$
  Executed with only 2 CNOTs and virtual single-qubit phase updates.

---

### 2.6 Controlled-Rotation Gates ($\text{CR}_x(\theta), \text{CR}_y(\theta), \text{CR}_z(\theta)$)
* **Mathematical Actions:** Rotate target by $\theta$ around specified axis conditioned on control $|1\rangle$.
* **Decompositions:**
  - $\text{CR}_x(\theta) = (I \otimes R_x(\theta/2)) \cdot \text{CNOT} \cdot (I \otimes R_x(-\theta/2)) \cdot \text{CNOT}$
  - $\text{CR}_y(\theta) = (I \otimes R_y(\theta/2)) \cdot \text{CNOT} \cdot (I \otimes R_y(-\theta/2)) \cdot \text{CNOT}$
  - $\text{CR}_z(\theta) = (I \otimes R_z(\theta/2)) \cdot \text{CNOT} \cdot (I \otimes R_z(-\theta/2)) \cdot \text{CNOT}$

---

### 2.7 SWAP Gate
* **Matrix Representation:**
  $$\text{SWAP} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$
* **Mathematical Action:** Swaps qubit states: $|01\rangle \leftrightarrow |10\rangle$.
* **Canonical Decomposition (3 CNOTs):**
  $$\text{SWAP} = \text{CNOT}_{12} \cdot \text{CNOT}_{21} \cdot \text{CNOT}_{12}$$

---

### 2.8 $\text{iSWAP}$ Gate
* **Matrix Representation:**
  $$\text{iSWAP} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & i & 0 \\ 0 & i & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$
* **Mathematical Action:** Swaps basis states while imparting an imaginary phase factor $+i$ on $|01\rangle$ and $|10\rangle$.
* **Physical Origin:** Generated by native isotropic XY coupling Hamiltonian $\hat{H}_{XY} = \frac{\hbar J}{2}(\hat{\sigma}_x \hat{\sigma}_x + \hat{\sigma}_y \hat{\sigma}_y)$ acting for duration $\tau = \frac{\pi}{2J}$:
  $$\text{iSWAP} = \exp\left( -i \frac{\pi}{4} (\hat{\sigma}_x \hat{\sigma}_x + \hat{\sigma}_y \hat{\sigma}_y) \right)$$

---

### 2.9 Square Root of SWAP ($\sqrt{\text{SWAP}}$)
* **Matrix Representation:**
  $$\sqrt{\text{SWAP}} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & \frac{1+i}{2} & \frac{1-i}{2} & 0 \\ 0 & \frac{1-i}{2} & \frac{1+i}{2} & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix}$$
* **Entanglement Power:** Maximally entangling gate; transforms unentangled product state $|01\rangle$ into a maximally entangled state. Two applications yield a full SWAP.

---

### 2.10 Echoed Cross-Resonance Gate ($\text{ECR}$)
* **Matrix Representation:**
  $$\text{ECR} = \frac{1}{\sqrt{2}} \begin{pmatrix} 0 & 0 & 1 & i \\ 0 & 0 & i & 1 \\ 1 & -i & 0 & 0 \\ -i & 1 & 0 & 0 \end{pmatrix}$$
* **Physical Mechanism:** Formed by driving the control qubit at the transition frequency of the target qubit with an active refocusing $\pi$-pulse on the control to cancel unwanted $ZX$ and $ZI$ residual terms.

---

### 2.11 Ising Coupling Gates ($R_{xx}(\theta), R_{yy}(\theta), R_{zz}(\theta)$)
* **$R_{xx}(\theta)$ Generator:**
  $$R_{xx}(\theta) = \exp\left( -i \frac{\theta}{2} (\hat{\sigma}_x \otimes \hat{\sigma}_x) \right) = \begin{pmatrix} \cos(\theta/2) & 0 & 0 & -i\sin(\theta/2) \\ 0 & \cos(\theta/2) & -i\sin(\theta/2) & 0 \\ 0 & -i\sin(\theta/2) & \cos(\theta/2) & 0 \\ -i\sin(\theta/2) & 0 & 0 & \cos(\theta/2) \end{pmatrix}$$
* **$R_{yy}(\theta)$ Generator:**
  $$R_{yy}(\theta) = \exp\left( -i \frac{\theta}{2} (\hat{\sigma}_y \otimes \hat{\sigma}_y) \right)$$
* **$R_{zz}(\theta)$ Generator:**
  $$R_{zz}(\theta) = \exp\left( -i \frac{\theta}{2} (\hat{\sigma}_z \otimes \hat{\sigma}_z) \right) = \text{diag}\left( e^{-i\theta/2}, e^{i\theta/2}, e^{i\theta/2}, e^{-i\theta/2} \right)$$
  - *Synthesis via CNOT:* $R_{zz}(\theta) = \text{CNOT} \cdot (I \otimes R_z(\theta)) \cdot \text{CNOT}$.

---

### 2.12 Berkeley Gate ($B$ Gate)
* **Matrix Representation:**
  $$B = \begin{pmatrix} \cos(\pi/8) & 0 & 0 & i\sin(\pi/8) \\ 0 & \cos(3\pi/8) & i\sin(3\pi/8) & 0 \\ 0 & i\sin(3\pi/8) & \cos(3\pi/8) & 0 \\ i\sin(\pi/8) & 0 & 0 & \cos(\pi/8) \end{pmatrix}$$
* **Significance:** A maximally entangling, canonical two-qubit gate designed to construct arbitrary two-qubit unitaries with at most two applications plus local single-qubit rotations.

---

### 2.13 Fermionic Simulation Gate ($\text{fSim}(\theta, \phi)$)
* **Matrix Representation:**
  $$\text{fSim}(\theta, \phi) = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & \cos\theta & -i\sin\theta & 0 \\ 0 & -i\sin\theta & \cos\theta & 0 \\ 0 & 0 & 0 & e^{-i\phi} \end{pmatrix}$$
* **Significance:** Simultaneously applies an $\text{iSWAP}$-like exchange rotation by angle $\theta$ and a controlled phase shift $\phi$ on $|11\rangle$. Crucial for simulating fermionic Hamiltonians in quantum chemistry and condensed matter physics on $^{229}\text{Th}$ processors.
