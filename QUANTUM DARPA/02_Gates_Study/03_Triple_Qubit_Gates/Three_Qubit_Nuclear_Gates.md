# Triple-Qubit Gates for $^{229}\text{Th}$ Nuclear Quantum Processors

**Module:** 02_Gates_Study / 03_Triple_Qubit_Gates  
**Document:** Three_Qubit_Nuclear_Gates.md  
**Scope:** Reversible Computing, $8 \times 8$ Matrix Formulations, $T$-Count Minimization, and Pulse Decompositions

---

## 1. Significance in Nuclear Architectures

Triple-qubit gates are the backbone of:
1. **Reversible Classical Logic:** Quantum processors can execute any classical computation without energy dissipation if built from reversible gates.
2. **Quantum Error Correction (QEC):** Parity check syndrome measurements in Steane [[7,1,3]] and surface codes rely on multi-controlled gates.
3. **Multi-Nucleus Interactions:** In a Coulomb crystal of $^{229}\text{Th}^{3+}$ ions, collective phonon modes allow simultaneous geometric phase accumulation across three nuclei, bypassing lengthy CNOT decompositions.

---

## 2. Exhaustive Triple-Qubit Gate Catalog

Ordered 3-qubit computational basis: $\{|000\rangle, |001\rangle, |010\rangle, |011\rangle, |100\rangle, |101\rangle, |110\rangle, |111\rangle\}$.

### 2.1 Toffoli Gate ($\text{CCNOT}$ / $\text{CCX}$)
* **Matrix Representation ($8 \times 8$):**
  $$\text{CCNOT} = \begin{pmatrix} 
  1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 \\
  0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 
  \end{pmatrix}$$
* **Mathematical Action:** $|c_1, c_2, t\rangle \to |c_1, c_2, t \oplus (c_1 \cdot c_2)\rangle$. Target bit $t$ inverts if and only if $c_1 = c_2 = 1$.
* **Canonical Clifford + $T$ Decomposition:**
  A Toffoli gate cannot be implemented with Clifford gates alone; it strictly requires non-Clifford resources. The standard optimal decomposition requires **6 CNOT gates and 7 $T/T^\dagger$ gates** ($T$-count = 7):
  ```
  c1: ---------------------*-------------------*-------*-------T-------
                           |                   |       |
  c2: ---------*-----------|-------*-----------|---T---|---T*--*-------
               |           |       |           |   |   |
   t: --H--*---|---T*--*---|---T---|---T*--*---|---T---H---------------
           |   |       |   |       |       |   |
  ```
  Mathematical Sequence:
  $$H_3 \cdot \text{CNOT}_{2,3} \cdot T_3^\dagger \cdot \text{CNOT}_{1,3} \cdot T_3 \cdot \text{CNOT}_{2,3} \cdot T_3^\dagger \cdot \text{CNOT}_{1,3} \cdot T_2 \cdot T_3 \cdot H_3 \cdot \text{CNOT}_{1,2} \cdot T_1 \cdot T_2^\dagger \cdot \text{CNOT}_{1,2}$$

---

### 2.2 Fredkin Gate ($\text{CSWAP}$)
* **Matrix Representation ($8 \times 8$):**
  $$\text{CSWAP} = \begin{pmatrix} 
  1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\
  0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 
  \end{pmatrix}$$
* **Mathematical Action:** Swaps target qubits $t_1$ and $t_2$ if control $c = |1\rangle$:
  $$|1, 0, 1\rangle \leftrightarrow |1, 1, 0\rangle$$
* **Synthesis via Toffoli & CNOTs:**
  $$\text{CSWAP} = \text{CNOT}_{t_2, t_1} \cdot \text{CCNOT}_{c, t_1, t_2} \cdot \text{CNOT}_{t_2, t_1}$$
  Executed with **1 Toffoli + 2 CNOTs** (or 8 2-qubit gates total).

---

### 2.3 Double-Controlled Z Gate ($\text{CCZ}$)
* **Matrix Representation ($8 \times 8$):**
  $$\text{CCZ} = \text{diag}(1, 1, 1, 1, 1, 1, 1, -1)$$
* **Action & Symmetry:** Imparts a $-1$ phase exclusively onto the state $|111\rangle$. It is completely permutation-symmetric across all three qubits:
  $$\text{CCZ}_{1,2,3} = \text{CCZ}_{2,1,3} = \text{CCZ}_{3,2,1}$$
* **Relation to Toffoli:**
  $$\text{CCNOT}_{1,2,3} = (I \otimes I \otimes H) \cdot \text{CCZ}_{1,2,3} \cdot (I \otimes I \otimes H)$$

---

### 2.4 Double-Controlled Phase Gate ($\text{CCP}(\phi)$)
* **Matrix Representation ($8 \times 8$):**
  $$\text{CCP}(\phi) = \text{diag}(1, 1, 1, 1, 1, 1, 1, e^{i\phi})$$
* **Action:** Imparts a continuous phase shift $\phi$ to the joint state $|111\rangle$.
* **Circuit Identity:**
  $$\text{CCP}(\phi) = \text{CP}_{2,3}(\phi/2) \cdot \text{CNOT}_{1,2} \cdot \text{CP}_{2,3}(-\phi/2) \cdot \text{CNOT}_{1,2} \cdot \text{CP}_{1,3}(\phi/2)$$

---

### 2.5 Peres Gate
* **Matrix Representation ($8 \times 8$):**
  $$\text{Peres} = \begin{pmatrix} 
  1 & 0 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 1 & 0 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 1 & 0 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 1 & 0 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 0 & 0 & 1 \\
  0 & 0 & 0 & 0 & 0 & 0 & 1 & 0 \\
  0 & 0 & 0 & 0 & 1 & 0 & 0 & 0 \\
  0 & 0 & 0 & 0 & 0 & 1 & 0 & 0 
  \end{pmatrix}$$
* **Structure:** Combines a Toffoli gate and a CNOT gate in sequence:
  $$\text{Peres}(A, B, C) = \text{CNOT}_{A, B} \cdot \text{CCNOT}_{A, B, C}$$
* **Quantum Advantage:** In reversible logic synthesis, the Peres gate exhibits a **lower quantum cost (cost = 4)** than an isolated Toffoli gate (cost = 5), drastically reducing pulse counts in arithmetic circuits (quantum adders, multipliers).

---

### 2.6 Deutsch Gate ($D(\theta)$)
* **Matrix Representation ($8 \times 8$):**
  $$D(\theta) = \begin{pmatrix} 
  I_6 & 0 \\
  0 & \begin{pmatrix} i\cos\theta & \sin\theta \\ \sin\theta & i\cos\theta \end{pmatrix}
  \end{pmatrix}$$
* **Foundational Impact:** Proposed by David Deutsch in 1989 as the **first single universal quantum logic gate**. Any quantum circuit of arbitrary width can be built solely by connecting Deutsch gates with different values of $\theta$ (without requiring separate 1-qubit or 2-qubit gates).
* **Special Case:** For $\theta = \pi/2$, the Deutsch gate reduces directly to the Toffoli gate (up to a global phase).
