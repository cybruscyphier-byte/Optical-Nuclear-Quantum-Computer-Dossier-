# Multi-Qubit Scalable Gates for $^{229}\text{Th}$ Processors

**Module:** 02_Gates_Study / 04_Multi_Qubit_Gates  
**Document:** Multi_Qubit_Nuclear_Gates.md  
**Scope:** Scaling to $n \ge 4$ Qubits, Global Collective Entanglement, Algorithmic Core Blocks, and Compaction

---

## 1. Algorithmic Scaling in Nuclear Arrays

When scaling to $n \ge 4$ qubits in $^{229}\text{Th}$, synthesizing multi-qubit operations purely from 2-qubit CNOT cascades introduces polynomial circuit depth growth ($O(n^2)$ or $O(n)$ with ancillae). However, in trapped $^{229}\text{Th}^{3+}$ ion chains, **global laser illumination couples to all ions simultaneously**, providing native $O(1)$ multi-qubit entangling gates.

---

## 2. Multi-Qubit Gate Catalog & Decompositions

### 2.1 Multi-Controlled X Gate ($C^n X$ / $\text{MCX}$)
* **Mathematical Definition ($2^{n+1} \times 2^{n+1}$):**
  $$C^n X |c_1, c_2, \dots, c_n, t\rangle = |c_1, c_2, \dots, c_n, \; t \oplus (c_1 \land c_2 \land \dots \land c_n)\rangle$$
* **Ancilla-Free Decomposition (Barenco Construction):**
  For $n=4$ (4 control qubits, 1 target qubit), an ancilla-free decomposition requires **$2^n - 1 = 15$ two-qubit gates**.
* **Linear Ancilla Decomposition ($O(n)$ Depth):**
  Using $n-2$ clean ancilla nuclear spins, $C^n X$ decomposes into a ladder of $2n - 3$ Toffoli gates:
  ```
  c1: -----*-----------------------------*-----
           |                             |
  c2: -----*-----------------------------*-----
           |                             |
  a1: ----(X)----*-----------------*----(X)----
                 |                 |
  c3: -----------*-----------------*-----------
                 |                 |
  a2: -----------(X)-----*----(X)--------------
                         |
  c4: -------------------*---------------------
                         |
   t: ------------------(X)--------------------
  ```
  Total $T$-depth scales as $O(n)$, maintaining high fidelity on nuclear spin registers.

---

### 2.2 Multi-Controlled Z Gate ($C^n Z$ / $\text{MCZ}$)
* **Mathematical Definition:**
  $$C^n Z = I_{2^n} - 2 |11\dots 1\rangle\langle 11\dots 1| = \text{diag}(1, 1, \dots, 1, -1)$$
* **Relationship to $C^n X$:**
  $$C^n Z = (I^{\otimes (n-1)} \otimes H) \cdot C^n X \cdot (I^{\otimes (n-1)} \otimes H)$$
  Because $C^n Z$ is completely symmetric under permutation of all $n$ qubits, any qubit can serve as the target.

---

### 2.3 Multi-Controlled Unitary Gate ($C^n U$)
* **Mathematical Definition:**
  Applies an arbitrary single-qubit unitary $U \in SU(2)$ to the target qubit if and only if all $n$ control qubits are in $|1\rangle$:
  $$C^n U = |11\dots 1\rangle\langle 11\dots 1| \otimes U + \left( I_{2^n} - |11\dots 1\rangle\langle 11\dots 1| \right) \otimes I$$
* **Spectral Decomposition:**
  Writing $U = R_z(\phi) R_y(\theta) R_z(\lambda) = A X B X C$ where $A B C = I$:
  $$C^n U = (I^{\otimes n} \otimes A) \cdot C^n X \cdot (I^{\otimes n} \otimes B) \cdot C^n X \cdot (I^{\otimes n} \otimes C)$$

---

### 2.4 Global Mølmer–Sørensen Gate ($\text{MS}_n(\theta)$)
* **Hardware-Native Multi-Qubit Entangler:**
  In an ion trap containing $n$ $^{229}\text{Th}^{3+}$ ions, illuminating the entire chain with a single bichromatic laser beam couples all pairs equally to the center-of-mass (COM) motional mode:
  $$\hat{H}_{\text{MS, global}} = \hbar J \sum_{i < j}^{n} \hat{\sigma}_{ix} \hat{\sigma}_{jx} = \frac{\hbar J}{2} \left[ \left( \sum_{i=1}^n \hat{\sigma}_{ix} \right)^2 - \sum_{i=1}^n \hat{I} \right]$$
* **The Global Unitary Operator:**
  $$\text{MS}_n(\theta) = \exp\left( -i \frac{\theta}{4} \hat{S}_x^2 \right), \quad \text{where } \hat{S}_x = \sum_{i=1}^n \hat{\sigma}_{ix}$$
* **Single-Step GHZ State Generation:**
  Applying a global $\text{MS}_n(\pi/2)$ pulse directly creates an $n$-qubit Greenberger–Horne–Zeilinger ($\text{GHZ}$) maximally entangled state in **$O(1)$ time complexity** (independent of chain length $n$):
  $$|00\dots 0\rangle \xrightarrow{\text{MS}_n(\pi/2)} \frac{|00\dots 0\rangle + i |11\dots 1\rangle}{\sqrt{2}}$$
  This is a paramount scaling advantage over superconducting planar architectures.

---

### 2.5 Quantum Fourier Transform ($\text{QFT}_n$)
* **Mathematical Transformation:**
  Maps an input computational basis state $|j\rangle = |j_1 j_2 \dots j_n\rangle$ into the phase-encoded frequency basis:
  $$\text{QFT}_n |j\rangle = \frac{1}{\sqrt{2^n}} \sum_{k=0}^{2^n - 1} e^{2\pi i j k / 2^n} |k\rangle = \frac{1}{\sqrt{2^n}} \bigotimes_{l=1}^n \left( |0\rangle + e^{2\pi i j / 2^l} |1\rangle \right)$$
* **Algorithmic Circuit Layout:**
  Synthesized using $n$ Hadamard gates and $\frac{n(n-1)}{2}$ controlled-phase rotation gates $R_k = \text{diag}(1, e^{2\pi i / 2^k})$:
  ```
  q0: --H--R2--R3-- ... --Rn---------------------------------------x---
           |   |          |                                        |
  q1: -----*---|--- ... --|---H--R2-- ... --R(n-1)-----------------|-x-
               *          |      |          |                      | |
  q2: --------------------*------*--- ... --|---H--R2-------------x | |
                                            |      |              | | |
  qn: --------------------------------------*------*--- ... --H---x-x-x
  ```
  Total 2-qubit gate count: $N_{\text{gates}} = \frac{n(n-1)}{2} = O(n^2)$.

---

### 2.6 Grover Diffusion Operator ($\mathcal{D}_n$)
* **Mathematical Definition:**
  The reflection operator around the uniform superposition state $|\psi\rangle = \frac{1}{\sqrt{2^n}} \sum_{x=0}^{2^n-1} |x\rangle$:
  $$\mathcal{D}_n = 2 |\psi\rangle\langle\psi| - I_{2^n}$$
* **Exact Circuit Decomposition:**
  $$\mathcal{D}_n = H^{\otimes n} \cdot \left( 2 |0\rangle^{\otimes n}\langle 0|^{\otimes n} - I_{2^n} \right) \cdot H^{\otimes n} = H^{\otimes n} \cdot X^{\otimes n} \cdot (C^{n-1} Z) \cdot X^{\otimes n} \cdot H^{\otimes n}$$
  In nuclear circuits, this requires only two layers of parallel single-qubit $H$ and $X$ rotations flanking a single multi-controlled phase flip ($C^{n-1} Z$).
