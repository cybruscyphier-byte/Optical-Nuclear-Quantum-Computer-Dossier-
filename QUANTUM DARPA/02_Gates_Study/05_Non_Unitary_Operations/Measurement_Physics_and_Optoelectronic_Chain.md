# Quantum Measurement Physics & Optoelectronic Detection Chain in $^{229}\text{Th}$

**Module:** 02_Gates_Study / 05_Non_Unitary_Operations  
**Document:** Measurement_Physics_and_Optoelectronic_Chain.md  
**Scope:** Quantum State Collapse, POVMs, Optoelectronic Hardware Chain, Statistical Thresholding, and Arbitrary Basis Readout

---

## 1. Mathematical Formalism of Measurement

In quantum computing, measurement is an irreversible non-unitary transformation that collapses a coherent superposition into an observable classical bit.

### 1.1 Projective von Neumann Measurement ($Z$-Basis)
For an arbitrary single-qubit nuclear state:
$$|\psi\rangle = \alpha |0\rangle + \beta |1\rangle \quad (|\alpha|^2 + |\beta|^2 = 1)$$

The projection operators onto the computational basis $\{|0\rangle, |1\rangle\}$ are:
$$\hat{\Pi}_0 = |0\rangle\langle 0| = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \quad \hat{\Pi}_1 = |1\rangle\langle 1| = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}$$

By the **Born rule**, the probability of obtaining outcome $m \in \{0, 1\}$ is:
$$P(0) = \langle\psi|\hat{\Pi}_0|\psi\rangle = |\alpha|^2, \quad P(1) = \langle\psi|\hat{\Pi}_1|\psi\rangle = |\beta|^2$$

Upon measurement, the state collapses instantly to:
$$|\psi\rangle \xrightarrow{\text{Outcome } 0} \frac{\hat{\Pi}_0 |\psi\rangle}{\sqrt{P(0)}} = |0\rangle, \qquad |\psi\rangle \xrightarrow{\text{Outcome } 1} \frac{\hat{\Pi}_1 |\psi\rangle}{\sqrt{P(1)}} = |1\rangle$$

---

## 2. The Complete Physical Optoelectronic Chain

How do we physically observe the nuclear state of a single $^{229}\text{Th}^{3+}$ ion? The full detection pipeline traverses six distinct hardware stages:

```
[Stage 1: Trapped 229Th 3+ Ion Core]
   |  - State |0> (Bright) vs State |1> (Dark)
   |  - Nuclear hyperfine shift Delta_HFS splits outer electron resonance
   v
[Stage 2: Resonant Optical Driving]
   |  - Red Cycling Laser (690.3 nm): 5f_5/2 <===> 6d_3/2 (Scatters 10^7 photons/sec)
   |  - Infrared Repump Laser (984.3 nm): 6d_3/2 <===> 5f_7/2
   v
[Stage 3: High-NA Collection Optics]
   |  - In-Vacuo Aspheric Objective Lens (NA = 0.55, working distance = 12 mm)
   |  - Solid angle photon collection efficiency: eta_collection ~ 4% - 8%
   v
[Stage 4: Spectral & Spatial Filtering]
   |  - Narrowband Interference Bandpass Filter (690 nm +/- 1 nm, OD > 6 at laser scatter)
   |  - Confocal pinhole (suppresses ambient stray room light)
   v
[Stage 5: Single-Photon Detector]
   |  - Solar-Blind Photomultiplier Tube (PMT) or Single-Photon Avalanche Diode (SPAD)
   |  - Quantum efficiency: eta_det ~ 35% - 50%, Dark count rate < 20 counts/sec
   v
[Stage 6: Real-Time FPGA Discriminator]
   |  - High-speed Time-to-Digital Converter (TDC) / Pulse Counter
   |  - Binary classification: If Photon Count k >= k_threshold -> Output "0", else "1"
   v
[Classical Bit Stream: 0 or 1 fed to Host Processor]
```

---

## 3. Statistical Signal Discrimination & Bayesian Thresholding

During a measurement exposure window of duration $\tau_{\text{meas}} = 1.0\text{ ms}$, the number of detected photons $k$ follows a **Poisson distribution**:

$$P(k \mid \lambda) = \frac{\lambda^k e^{-\lambda}}{k!}$$

### 3.1 Mean Photon Rates
1. **Bright State ($|0\rangle$):**
   $$\mu_{\text{bright}} = \gamma_{\text{scat}} \times \eta_{\text{coll}} \times \eta_{\text{trans}} \times \eta_{\text{det}} \times \tau_{\text{meas}}$$
   Using $\gamma_{\text{scat}} = 2.8 \times 10^6\text{ photons/s}$, $\eta_{\text{coll}} = 0.05$, $\eta_{\text{trans}} = 0.85$, $\eta_{\text{det}} = 0.35$:
   $$\mu_{\text{bright}} \approx (2.8 \times 10^6) \times (0.05 \times 0.85 \times 0.35) \times (10^{-3}\text{ s}) \approx \mathbf{41.6\text{ photons}}$$
2. **Dark State ($|1\rangle$):**
   The laser is detuned from the dark state by $\Delta_{\text{HFS}} \approx 2\pi \times 500\text{ MHz} \gg \Gamma$. The only detected counts are stray laser scatter and PMT thermal dark pulses ($R_{\text{dark}} \approx 25\text{ counts/s}$):
   $$\mu_{\text{dark}} = R_{\text{dark}} \times \tau_{\text{meas}} = 25 \times 10^{-3} \approx \mathbf{0.025\text{ photons}}$$

```
Probability Density
    ^
    |    P(k | Dark)                         P(k | Bright)
    |     [\mu_d = 0.025]                     [\mu_b = 41.6]
    |      |                                       |
    |     |||                                    |||||||
    |    |||||                                 |||||||||||
    |   |||||||                               |||||||||||||
    +---+---+---+----------------------------+------+------+---> Photon Count (k)
        0   1   2  [Threshold k_th = 4]     30     40     50
```

### 3.2 Setting the Optimal Decision Threshold ($k_{\text{thresh}}$)
We define the decision rule:
$$\text{If } k \ge k_{\text{thresh}} \implies \text{Declare } |0\rangle \quad (\text{Bright})$$
$$\text{If } k < k_{\text{thresh}} \implies \text{Declare } |1\rangle \quad (\text{Dark})$$

The two error probabilities are:
1. **False Dark Error (Bright misidentified as Dark):**
   $$P_{\text{false dark}} = \sum_{k=0}^{k_{\text{thresh}}-1} \frac{\mu_{\text{bright}}^k e^{-\mu_{\text{bright}}}}{k!}$$
   For $k_{\text{thresh}} = 4$ and $\mu_{\text{bright}} = 41.6$:
   $$P_{\text{false dark}} \approx e^{-41.6} \left( 1 + 41.6 + \frac{41.6^2}{2} + \frac{41.6^3}{6} \right) \approx \mathbf{1.2 \times 10^{-14}}$$
2. **False Bright Error (Dark misidentified as Bright):**
   $$P_{\text{false bright}} = 1 - \sum_{k=0}^{k_{\text{thresh}}-1} \frac{\mu_{\text{dark}}^k e^{-\mu_{\text{dark}}}}{k!}$$
   For $k_{\text{thresh}} = 4$ and $\mu_{\text{dark}} = 0.025$:
   $$P_{\text{false bright}} \approx \frac{0.025^4 e^{-0.025}}{24} \approx \mathbf{1.6 \times 10^{-8}}$$

### Total Readout Fidelity:
$$\mathcal{F}_{\text{readout}} = 1 - \frac{1}{2}(P_{\text{false dark}} + P_{\text{false bright}}) > \mathbf{99.999\%}$$
In experimental practice, imperfect optical pumping and laser intensity noise cap the realistic fidelity at **$99.95\% - 99.98\%$**, exceeding standard fault-tolerance thresholds.

---

## 4. Measuring in Arbitrary Quantum Bases ($X, Y, Z$)

The physical optoelectronic detector strictly measures in the computational **$Z$-basis** ($|0\rangle$ vs $|1\rangle$). To measure along any other axis on the Bloch sphere, we perform a **basis-transformation rotation** immediately before the physical measurement pulse:

```
Arbitrary Basis Measurement Paradigm:
|psi> ----[ Basis Rotation U_basis^dagger ]----[ Physical Z-Measurement ]====> Outcome
```

### 4.1 Measurement in the Pauli-$X$ Basis ($|+\rangle, |-\rangle$)
- The eigenstates of $\hat{\sigma}_x$ are:
  $$|+\rangle = \frac{|0\rangle + |1\rangle}{\sqrt{2}}, \quad |-\rangle = \frac{|0\rangle - |1\rangle}{\sqrt{2}}$$
- **Protocol:** Apply a Hadamard gate ($H$) prior to readout:
  $$H |+\rangle = |0\rangle, \quad H |-\rangle = |1\rangle$$
- Outcome $0$ indicates state was $|+\rangle$; outcome $1$ indicates state was $|-\rangle$.

### 4.2 Measurement in the Pauli-$Y$ Basis ($|+i\rangle, |-i\rangle$)
- The eigenstates of $\hat{\sigma}_y$ are:
  $$|+i\rangle = \frac{|0\rangle + i|1\rangle}{\sqrt{2}}, \quad |-i\rangle = \frac{|0\rangle - i|1\rangle}{\sqrt{2}}$$
- **Protocol:** Apply $S^\dagger = P(-\pi/2)$ followed by Hadamard ($H$) prior to readout:
  $$H \cdot S^\dagger |+i\rangle = H \left( \frac{|0\rangle + |1\rangle}{\sqrt{2}} \right) = |0\rangle$$
  $$H \cdot S^\dagger |-i\rangle = H \left( \frac{|0\rangle - |1\rangle}{\sqrt{2}} \right) = |1\rangle$$

### 4.3 Measurement Along Any Arbitrary Bloch Vector $\hat{\mathbf{n}}(\theta, \phi)$
To measure along direction $\hat{\mathbf{n}} = (\sin\theta\cos\phi, \sin\theta\sin\phi, \cos\theta)$:
$$\text{Apply: } \hat{U}_{\text{rot}} = R_z(-\phi) \cdot R_y(-\theta) \quad \text{prior to } Z\text{-measurement}$$

---

## 5. Mid-Circuit Measurement & Real-Time Feedback in QEC

Because our nuclear readout is **Quantum Non-Demolition (QND)**, we can measure select ancilla qubits in the middle of a quantum computation without destroying the coherence of adjacent data qubits.

```
Parity Syndrome Measurement Circuit:
Data 1:   -------*-----------------------  (State Preserved!)
                 |
Data 2:   -------|-------*---------------  (State Preserved!)
                 |       |
Ancilla:  --|0>-(X)-----(X)---[ MEASURE ]  ===> Parity Bit (Even/Odd)
                                    |
                                    v (FPGA Feedback in < 1 microsecond)
Data 1:   ---------------------[ Correction ]
```

1. **Parity Extraction:** The two CNOT gates map the joint parity $\hat{\sigma}_{1z} \hat{\sigma}_{2z}$ of the data qubits onto the ancilla qubit.
2. **QND Readout:** The red laser illuminates only the ancilla ion (using tightly focused addressing optics).
3. **Low-Latency Feedback:** The FPGA evaluates the photon count in $1\text{ ms}$, determines whether a bit-flip error occurred, and issues a conditional correction $\pi$-pulse ($X$-gate) in $< 1\,\mu\text{s}$.
4. **Data Preservation:** The data nuclei remain shielded inside their electronic shells throughout the process, maintaining full quantum superpositions.
