# Single-Qubit Gates for $^{229}\text{Th}$ Nuclear Qubits: Theory, Pulse Synthesis, & Proofs

**Module:** 02_Gates_Study / 01_Single_Qubit_Gates  
**Document:** Single_Qubit_Nuclear_Gates.md  
**Scope:** Mathematical Proofs, Bloch Trajectories, and Pulse Engineering for All 1-Qubit Primitives

---

## 1. General Single-Qubit Physical Propagator

For a two-level nuclear subspace $\{|0\rangle, |1\rangle\}$ driven by a coherent transverse field (VUV optical laser at $148.38\text{ nm}$ or RF magnetic field at the nuclear Larmor frequency), the Hamiltonian in the rotating frame is:

$$\hat{H}_{\text{rot}}(t) = \frac{\hbar \Delta(t)}{2} \hat{\sigma}_z + \frac{\hbar \Omega(t)}{2} \left[ \cos(\phi) \hat{\sigma}_x + \sin(\phi) \hat{\sigma}_y \right]$$

On resonance ($\Delta = 0$), the time-evolution propagator over duration $\tau$ is:

$$\hat{U}(\tau) = \exp\left( - \frac{i}{\hbar} \int_0^\tau \hat{H}_{\text{rot}}(t') dt' \right) = \exp\left( - i \frac{\theta}{2} \left( \cos\phi \, \hat{\sigma}_x + \sin\phi \, \hat{\sigma}_y \right) \right)$$

where the rotation angle is defined as:
$$\theta = \int_0^\tau \Omega(t') dt'$$

Using Euler's formula for Pauli matrices $(\hat{\mathbf{n}} \cdot \hat{\boldsymbol{\sigma}})^2 = \hat{I}$:
$$\hat{U}(\theta, \phi) = \cos\left(\frac{\theta}{2}\right) \hat{I} - i \sin\left(\frac{\theta}{2}\right) \left[ \cos\phi \, \hat{\sigma}_x + \sin\phi \, \hat{\sigma}_y \right] = \begin{pmatrix} \cos(\frac{\theta}{2}) & -i e^{-i\phi} \sin(\frac{\theta}{2}) \\ -i e^{i\phi} \sin(\frac{\theta}{2}) & \cos(\frac{\theta}{2}) \end{pmatrix}$$

Every single-qubit gate is synthesized by selecting specific values of the pulse area $\theta$, carrier phase $\phi$, or local oscillator virtual frame shifts.

---

## 2. Exhaustive Single-Qubit Gate Catalog

### 2.1 Identity Gate ($I$)
* **Matrix Representation:**
  $$I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$$
* **Mathematical Properties:** $\det(I) = 1$, $\text{Tr}(I) = 2$, Eigenvalues: $\{+1, +1\}$.
* **Bloch Trajectory:** Fixed point; state vector $\vec{r} = (x, y, z)^T \to (x, y, z)^T$.
* **Physical Implementation:**
  - $\Omega(t) = 0$ for duration $\tau_{\text{idle}}$.
  - In a noisy environment, an identity operation can be executed as a **dynamical decoupling echo sequence** (e.g., $X - X$ or $Y - Y$ pair) to actively refocus environmental dephasing during wait cycles:
    $$I \equiv R_x(\pi) \cdot R_x(\pi) = (-i\hat{\sigma}_x)(-i\hat{\sigma}_x) = -\hat{I} \equiv \hat{I} \text{ (up to global phase)}$$

---

### 2.2 Pauli-X Gate ($X$ / Quantum NOT)
* **Matrix Representation:**
  $$X = \hat{\sigma}_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$
* **Mathematical Properties:** $X^\dagger = X$ (Hermitian), $X^2 = I$ (Involutory), $\det(X) = -1$, $\text{Tr}(X) = 0$, Eigenvalues: $\lambda = \pm 1$ with eigenstates $|\pm\rangle = \frac{1}{\sqrt{2}}(|0\rangle \pm |1\rangle)$.
* **Bloch Trajectory:** $180^\circ$ rotation around the $\hat{\mathbf{x}}$-axis: $(x, y, z) \to (x, -y, -z)$. Maps $|0\rangle \to |1\rangle$ and $|1\rangle \to |0\rangle$.
* **Physical Implementation & Proof:**
  - Set carrier phase $\phi = 0$.
  - Tune pulse duration $\tau$ such that $\theta = \int_0^\tau \Omega(t) dt = \pi$.
  - Evaluation:
    $$\hat{U}(\pi, 0) = \begin{pmatrix} \cos(\frac{\pi}{2}) & -i \sin(\frac{\pi}{2}) \\ -i \sin(\frac{\pi}{2}) & \cos(\frac{\pi}{2}) \end{pmatrix} = \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix} = -i \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} = -i X$$
  - The factor $-i = e^{-i\pi/2}$ is a global phase, physically undetectable in isolated single-qubit circuits.

---

### 2.3 Pauli-Y Gate ($Y$)
* **Matrix Representation:**
  $$Y = \hat{\sigma}_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}$$
* **Mathematical Properties:** $Y^\dagger = Y$, $Y^2 = I$, $\det(Y) = -1$, $\text{Tr}(Y) = 0$, Eigenvalues: $\pm 1$ with eigenstates $|\pm i\rangle = \frac{1}{\sqrt{2}}(|0\rangle \pm i|1\rangle)$.
* **Bloch Trajectory:** $180^\circ$ rotation around the $\hat{\mathbf{y}}$-axis: $(x, y, z) \to (-x, y, -z)$. Maps $|0\rangle \to i|1\rangle$ and $|1\rangle \to -i|0\rangle$.
* **Physical Implementation & Proof:**
  - Set carrier phase $\phi = \frac{\pi}{2}$ ($90^\circ$ shifted from the reference LO).
  - Pulse area $\theta = \pi$.
  - Evaluation:
    $$\hat{U}\left(\pi, \frac{\pi}{2}\right) = \begin{pmatrix} 0 & -i e^{-i\pi/2} \\ -i e^{i\pi/2} & 0 \end{pmatrix} = \begin{pmatrix} 0 & -i(-i) \\ -i(i) & 0 \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} = -i \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} = -i Y$$

---

### 2.4 Pauli-Z Gate ($Z$ / Phase-Flip)
* **Matrix Representation:**
  $$Z = \hat{\sigma}_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$$
* **Mathematical Properties:** $Z^\dagger = Z$, $Z^2 = I$, $\det(Z) = -1$, $\text{Tr}(Z) = 0$, Eigenvalues: $+1$ ($|0\rangle$), $-1$ ($|1\rangle$).
* **Bloch Trajectory:** $180^\circ$ rotation around the $\hat{\mathbf{z}}$-axis: $(x, y, z) \to (-x, -y, z)$. Leaves $|0\rangle$ unchanged and maps $|1\rangle \to -|1\rangle$.
* **Physical Implementation (Two Methods):**
  1. **Virtual-Z Gate ($Z_{\text{virtual}}$ - Zero Error, Zero Time):**
     Instead of physically pulsing the system, the classical controller shifts the phase coordinate of all subsequent pulses by $-\pi$:
     $$\phi_{\text{new}} = \phi_{\text{old}} - \pi$$
     This achieves **exact $100\%$ gate fidelity with zero latency and zero laser/RF power dissipation**.
  2. **Composite Transverse Pulse:**
     $$Z \equiv R_y\left(\frac{\pi}{2}\right) \cdot R_x(\pi) \cdot R_y\left(-\frac{\pi}{2}\right)$$

---

### 2.5 Hadamard Gate ($H$)
* **Matrix Representation:**
  $$H = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$
* **Mathematical Properties:** $H^\dagger = H$, $H^2 = I$, $\det(H) = -1$, $\text{Tr}(H) = 0$.
* **Bloch Trajectory:** Reflection across the $(\hat{\mathbf{x}} + \hat{\mathbf{z}})/\sqrt{2}$ diagonal axis:
  $$|0\rangle \to |+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}, \quad |1\rangle \to |-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$$
* **Physical Implementation & Decomposition:**
  A Hadamard gate is synthesized via a sequence of continuous rotations or virtual phase shifts:
  $$H = -i R_z(\pi) \cdot R_y\left(\frac{\pi}{2}\right) = -i \begin{pmatrix} -i & 0 \\ 0 & i \end{pmatrix} \cdot \begin{pmatrix} \cos\frac{\pi}{4} & -\sin\frac{\pi}{4} \\ \sin\frac{\pi}{4} & \cos\frac{\pi}{4} \end{pmatrix} \equiv \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$
  In pulse engineering, this is executed as:
  $$\text{Virtual-Z}\left(\frac{\pi}{2}\right) \longrightarrow \text{RF/VUV Pulse } R_x\left(\frac{\pi}{2}\right) \longrightarrow \text{Virtual-Z}\left(\frac{\pi}{2}\right)$$

---

### 2.6 Phase Shift Gate ($P(\phi)$)
* **Matrix Representation:**
  $$P(\phi) = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\phi} \end{pmatrix}$$
* **Mathematical Properties:** $\det(P) = e^{i\phi}$, $\text{Tr}(P) = 1 + e^{i\phi}$.
* **Bloch Trajectory:** Rotation around the $\hat{\mathbf{z}}$-axis by angle $\phi$.
* **Physical Implementation:**
  Executed natively via software **Virtual-Z phase tracking**:
  $$\phi_{\text{ref}} \to \phi_{\text{ref}} - \phi$$

---

### 2.7 S Gate (Phase Gate, $\pi/2$) & $S^\dagger$
* **Matrix Representation:**
  $$S = P\left(\frac{\pi}{2}\right) = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}, \quad S^\dagger = P\left(-\frac{\pi}{2}\right) = \begin{pmatrix} 1 & 0 \\ 0 & -i \end{pmatrix}$$
* **Mathematical Properties:** $S^2 = Z$, $S^\dagger S = I$, $\det(S) = i$.
* **Bloch Trajectory:** $90^\circ$ rotation around the $\hat{\mathbf{z}}$-axis. Maps $|+\rangle \to |+i\rangle$.
* **Physical Implementation:** Virtual-Z update of $\Delta \phi = -\pi/2$ (for $S$) and $\Delta \phi = +\pi/2$ (for $S^\dagger$).

---

### 2.8 T Gate ($\pi/8$ Gate) & $T^\dagger$
* **Matrix Representation:**
  $$T = P\left(\frac{\pi}{4}\right) = \begin{pmatrix} 1 & 0 \\ 0 & e^{i\pi/4} \end{pmatrix}, \quad T^\dagger = \begin{pmatrix} 1 & 0 \\ 0 & e^{-i\pi/4} \end{pmatrix}$$
* **Mathematical Properties:** $T^2 = S$, $T^4 = Z$, $T^8 = I$.
* **Critical Importance:** The $T$ gate is non-Clifford. Clifford gates $\{H, S, \text{CNOT}\}$ + $T$ gate forms a **universal quantum gate set**.
* **Physical Implementation:** Virtual-Z update of $\Delta \phi = -\pi/4$ (for $T$) and $\Delta \phi = +\pi/4$ (for $T^\dagger$).

---

### 2.9 Square Root of NOT Gate ($\sqrt{X}$ / SX)
* **Matrix Representation:**
  $$\sqrt{X} = \frac{1}{2} \begin{pmatrix} 1+i & 1-i \\ 1-i & 1+i \end{pmatrix} = \frac{e^{i\pi/4}}{\sqrt{2}} \begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix}$$
* **Mathematical Properties:** $(\sqrt{X})^2 = X$.
* **Bloch Trajectory:** $90^\circ$ rotation around the $\hat{\mathbf{x}}$-axis: $|0\rangle \to \frac{1}{\sqrt{2}}(|0\rangle - i|1\rangle)$.
* **Physical Implementation:**
  - Carrier phase $\phi = 0$.
  - Pulse area $\theta = \frac{\pi}{2}$:
    $$\hat{U}\left(\frac{\pi}{2}, 0\right) = \begin{pmatrix} \cos\frac{\pi}{4} & -i\sin\frac{\pi}{4} \\ -i\sin\frac{\pi}{4} & \cos\frac{\pi}{4} \end{pmatrix} = \frac{1}{\sqrt{2}} \begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix} = e^{-i\pi/4} \sqrt{X}$$

---

### 2.10 Continuous Rotation Gates: $R_x(\theta), R_y(\theta), R_z(\theta)$

* **Rotation around X ($R_x(\theta)$):**
  $$R_x(\theta) = \exp\left(-i \frac{\theta}{2} \hat{\sigma}_x\right) = \begin{pmatrix} \cos(\frac{\theta}{2}) & -i \sin(\frac{\theta}{2}) \\ -i \sin(\frac{\theta}{2}) & \cos(\frac{\theta}{2}) \end{pmatrix}$$
  - *Physical Drive:* Resonant carrier phase $\phi = 0$, pulse duration $\tau$ set to integrate $\int_0^\tau \Omega(t) dt = \theta$.

* **Rotation around Y ($R_y(\theta)$):**
  $$R_y(\theta) = \exp\left(-i \frac{\theta}{2} \hat{\sigma}_y\right) = \begin{pmatrix} \cos(\frac{\theta}{2}) & -\sin(\frac{\theta}{2}) \\ \sin(\frac{\theta}{2}) & \cos(\frac{\theta}{2}) \end{pmatrix}$$
  - *Physical Drive:* Resonant carrier phase $\phi = \frac{\pi}{2}$, pulse area $\theta$.

* **Rotation around Z ($R_z(\theta)$):**
  $$R_z(\theta) = \exp\left(-i \frac{\theta}{2} \hat{\sigma}_z\right) = \begin{pmatrix} e^{-i\theta/2} & 0 \\ 0 & e^{i\theta/2} \end{pmatrix} = e^{-i\theta/2} \begin{pmatrix} 1 & 0 \\ 0 & e^{i\theta} \end{pmatrix}$$
  - *Physical Drive:* Implemented instantaneously by updating the phase frame of the local oscillator by $-\theta$.

---

### 2.11 General Unitary Gate ($U / U3(\theta, \phi, \lambda)$)

Any mathematically possible single-qubit unitary operation $U \in SU(2)$ (up to global phase) is parameterized by three continuous Euler angles:

$$U3(\theta, \phi, \lambda) = \begin{pmatrix} \cos(\frac{\theta}{2}) & -e^{i\lambda}\sin(\frac{\theta}{2}) \\ e^{i\phi}\sin(\frac{\theta}{2}) & e^{i(\phi+\lambda)}\cos(\frac{\theta}{2}) \end{pmatrix}$$

#### Physical Decomposition onto $^{229}\text{Th}$ Pulse Primitives:
Every $U3(\theta, \phi, \lambda)$ can be executed using **exactly two physical $\sqrt{X}$ pulses** interspersed with **three Virtual-Z phase shifts**:

$$U3(\theta, \phi, \lambda) \equiv R_z(\phi) \cdot R_x\left(-\frac{\pi}{2}\right) \cdot R_z(\theta) \cdot R_x\left(\frac{\pi}{2}\right) \cdot R_z(\lambda)$$

```
Pulse Sequence Pipeline:
Time: ---------------------------------------------------------------------------->
Control: [Virtual-Z(lambda)] -> [Physical SX (+pi/2)] -> [Virtual-Z(theta)] -> [Physical SX (-pi/2)] -> [Virtual-Z(phi)]
```

Because Virtual-Z gates have **zero duration and zero infidelity**, any arbitrary single-qubit operation in $^{229}\text{Th}$ requires **only two calibrated $\frac{\pi}{2}$ physical pulses**, guaranteeing minimum exposure to decoherence!

---

## 3. Analytical Error Bounding for Single-Qubit Nuclear Gates

Let the physical pulse deviate from the ideal parameters by:
1. **Rabi Amplitude Error:** $\Omega(t) \to \Omega(t)(1 + \epsilon)$
2. **Frequency Detuning Error:** $\Delta = \omega_q - \omega \neq 0$
3. **Phase Jitter:** $\phi \to \phi + \delta\phi$

The perturbed Hamiltonian is:
$$\hat{H}_{\text{pert}} = \frac{\hbar \Delta}{2} \hat{\sigma}_z + \frac{\hbar \Omega (1 + \epsilon)}{2} \left[ \cos(\phi + \delta\phi)\hat{\sigma}_x + \sin(\phi + \delta\phi)\hat{\sigma}_y \right]$$

### Gate Infidelity Formula
The average gate infidelity $r = 1 - \mathcal{F}_{\text{avg}}$ for a target rotation $\theta = \pi$ is bounded to second order by:
$$r \approx \frac{1}{6} \left( \pi^2 \epsilon^2 + \frac{\Delta^2}{\Omega^2} + \delta\phi^2 \right)$$

### Mitigation via Composite Pulses:
To achieve fault-tolerant thresholds ($r < 10^{-4}$):
- **Broadband Robustness (BB1 Pulse):**
  A nominal rotation $R_\phi(\theta)$ is replaced by a 4-pulse composite sequence:
  $$R_{\text{BB1}}(\theta) = R_{\phi_1}(\pi) \cdot R_{\phi_2}(2\pi) \cdot R_{\phi_1}(\pi) \cdot R_\phi(\theta)$$
  where $\phi_1 = \arccos(-\theta / 4\pi)$ and $\phi_2 = 3\phi_1$.
  The BB1 sequence cancels amplitude errors up to third order: $r_{\text{BB1}} \propto \mathcal{O}(\epsilon^4)$.
