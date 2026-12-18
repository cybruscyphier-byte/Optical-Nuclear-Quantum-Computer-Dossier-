# Optical Nuclear Quantum Computer (ONQC): Comprehensive Architecture, Physics, Prototype & Hardware Upgrade Notes

**Program Reference:** `DARPA-PA-26-02-02-QBIT-PA-075 (MXO)`  
**System Name:** Optical Nuclear Quantum Computer (**ONQC**)  
**Core Microarchitecture:** **N-QCCD** (*Nuclear Quantum Charge-Coupled Device*)  
**Primary Physical Substrate:** Triply-Ionized Thorium-229 ($^{229}\text{Th}^{3+}$)  
**Source Synthesis Basis:** Master Technical Compilation (`Thorium-229 Nuclear Spin & Quantum Architectures`, Nov 2026) + N-QCCD, Stretch-Mode, Vacuum, Speed & Wavelength Architecture Reviews  

---

## 1. Defining the Core Architecture: ONQC & N-QCCD

The **Optical Nuclear Quantum Computer (ONQC)** replaces fragile, outer-electron-shell qubits (used in superconducting transmons, neutral Rydberg atoms, and conventional trapped ions like $^{171}\text{Yb}^+$ or $^{137}\text{Ba}^+$) with **femtometer-scale nuclear states** inside triply-ionized Thorium-229 ($^{229}\text{Th}^{3+}$), scaled using a **Quantum Charge-Coupled Device (N-QCCD)** microarchitecture.

### 1.1 The "Three-Tier" Functional Stack
1. **Memory & Logic Core (The Nucleus — $r_{\text{nucl}} \approx 7.3 \times 10^{-15}\text{ m}$):**
   - Stores quantum information inside nuclear isomer and nuclear spin manifolds shielded by **87 core electrons**.
   - Suppresses environmental blackbody radiation (BBR) shifts to $< 10^{-20}$ ($\alpha_n \sim 10^{-4}\text{–}10^{-5} \times \alpha_{\text{atomic}}$), DC Stark shifts to $< 10^{-21}$ (Sternheimer shielding), and magnetic noise by $> 60\text{ dB}$ ($\mu_N = \mu_B / 1{,}836$).
2. **Scalable Entangling Fabric (N-QCCD Zone Routing + Radial-Stretch Mode):**
   - Instead of holding $N$ ions in a single crowded linear chain (where vibrational modes overlap and crosstalk destroys gates as $N$ grows), ions are shuttled dynamically across segmented RF/DC electrodes into **isolated 2-to-4-ion gate zones**, **optically baffled storage bays**, and **shielded readout zones**.
   - **Nuclear Shuttling Immunity:** Standard electronic QCCD ions (e.g., Quantinuum) risk phase decoherence from transport fields and stray charges during shuttling. In ONQC, the surrounding electron cloud acts as a Faraday shield, leaving the nuclear superposition untouched during transport ($20\text{–}50\text{ }\mu\text{s}$ per zone hop).
3. **Optical Actuator, Readout & Networking Tier (The Single $5f^1$ Valence Electron):**
   - Serves as the "loudspeaker and optical handle" for laser Doppler cooling, Coulomb crystal confinement, fast Quantum Non-Demolition (QND) readout at **Deep Red ($690.3\text{ nm}$)** and **Infrared/NIR ($984.3\text{ nm} / 1{,}088\text{ nm}$)**, and fiber-compatible quantum networking.

---

## 2. The Core Qubit: Triply-Ionized Thorium-229 ($^{229}\text{Th}^{3+}$)

### 2.1 Measured Nuclear & Transition Invariants
*Note on Calibration Distinction (Ref. Master Dossier pp. 3–5):* Solid-state host measurements (UCLA) and $\text{CaF}_2$ VUV comb spectroscopy are reported separately from isolated trapped-ion values; isolated $^{229}\text{Th}^{3+}$ requires platform-specific VUV resonance locking.

| Property | Value | Role / Qualification |
| :--- | :--- | :--- |
| **Ground State ($|0\rangle$)** | $I_g^\pi = 5/2^+$ [Nilsson $5/2^+[633]$] | $6$ sublevels ($m_I \in \pm 1/2, \pm 3/2, \pm 5/2$); $\mu_g = +0.46(2)\,\mu_N$, $Q_g = +3.15(5)\,e\cdot\text{b}$; $\alpha$-decay $t_{1/2} = 7{,}932\text{ yr}$. |
| **Excited Isomer State ($|1\rangle$)** | $I_e^\pi = 3/2^+$ [Nilsson $3/2^+[631]$] | $4$ sublevels ($m_I' \in \pm 1/2, \pm 3/2$); $\mu_e = -0.07(1)\,\mu_N$, $Q_e = +1.8(2)\,e\cdot\text{b}$. |
| **Transition Energy ($\Delta E$)** | $8.355733\text{ eV}$ (solid-state) / $h\nu_0 = 8.355733552\text{ eV}$ (comb) | $\Delta E = 1.338736106 \times 10^{-18}\text{ J}$ ($\sim 133.5\text{ MHz}$ offset accounted between rounded solid-state vs comb energy). |
| **VUV Clock Frequency ($\nu_0$)** | $2{,}020{,}407{,}384{,}335(2)\text{ kHz}$ ($2{,}020.407384335\text{ THz}$) | $\omega_0 = 1.269459399 \times 10^{16}\text{ rad/s}$; Quality Factor $Q = \nu/\Delta\nu \sim 2 \times 10^{19}$. |
| **VUV Wavelength ($\lambda_0$)** | $148.3821(5)\text{ nm}$ ($148.382183\text{ nm}$ freq.-derived) | $k_0 = 4.2345 \times 10^7\text{ m}^{-1}$; M1 transition with weak E2 admixture ($\mu_{\text{eff}} \approx 0.15\,\mu_N$). |
| **Ion Mass & Charge** | $M = 229.0318\text{ amu}$ ($3.803 \times 10^{-25}\text{ kg}$), $q = +3e$ | $q = 4.8065 \times 10^{-19}\text{ C}$. |

### 2.2 Dual-Encoding Paradigms
* **Paradigm A (Optical Isomer Compute Qubit — VUV $148.3821\text{ nm}$):**  
  $|0\rangle_O \equiv |^{229g}\text{Th}^{3+}, I_g=5/2, m_I=+1/2\rangle$ and $|1\rangle_O \equiv |^{229m}\text{Th}^{3+}, I_m=3/2, m_I'=+1/2\rangle$. Used for fast universal single- and two-qubit optical gates.
* **Paradigm B (Ground Nuclear Spin Memory Qubit — RF/Raman $1\text{–}50\text{ MHz}$):**  
  Operates strictly inside the $I_g = 5/2^+$ ground manifold (selecting Zero-First-Order-Zeeman clock states, $\partial\nu/\partial B = 0$). Radiative decay is zero ($T_1$ bounded only by $7{,}932\text{ yr}$ $\alpha$-decay and trap storage).

### 2.3 Why Specifically $3+$ Charge State ($^{229}\text{Th}^{3+}$) Is the Gold Standard
| Charge State | Shell | Ionization Energy | Why Selected or Rejected |
| :--- | :--- | :--- | :--- |
| $\text{Th}^0$ | $[\text{Rn}]\,6d^2 7s^2$ | $6.31\text{ eV}$ | **FATAL:** $8.36\text{ eV} > 6.31\text{ eV}$. Excites Internal Conversion (IC); qubit dies in $\sim 10\text{ }\mu\text{s}$. |
| $\text{Th}^+ / \text{Th}^{2+}$ | Multi-valence open | $\sim 12.1\text{ / }20.0\text{ eV}$ | **UNUSABLE/SUBOPTIMAL:** Severe optical branching into metastable $d$-states; $>8$ cooling lasers needed. |
| **$\text{Th}^{3+}$** | **$[\text{Rn}]\,5f^1$** | **$28.8\text{ eV}$** | **GOLD STANDARD:** $28.8\text{ eV} > 3.4\times E_{\text{isomer}} \implies$ **IC strictly forbidden**; single hydrogen-like electron handle! |
| $\text{Th}^{4+}$ | $[\text{Rn}]$ closed | $\sim 58.0\text{ eV}$ | **DEAD ION:** Zero optical cooling/readout transitions ($> 50\text{ eV}$ EUV); cannot be cooled or read out. |

**The $+3e$ Electrostatic Entanglement Advantage over $+1e$ Ions ($^{171}\text{Yb}^+, ^{137}\text{Ba}^+, ^{40}\text{Ca}^+$):**
1. **$9\times$ Stronger Coulomb Bus Coupling:** Mutual Coulomb repulsion scales as $F_C = \frac{q_1 q_2}{4\pi\epsilon_0 r^2}$. For two $+3e$ ions, $q_1 q_2 = 9e^2$ ($9\times$ stiffer shared phonon spring than $+1e$ ions at equal distance).
2. **$3\times$ Higher Confinement Frequency per RF Volt:** $\omega \propto (q/m) V_{\text{RF}}$. Yields tighter Lamb-Dicke wavepackets and high secular frequencies ($\nu_z \approx 1.2\text{–}1.71\text{ MHz}$, $\nu_r \approx 3.8\text{–}5\text{ MHz}$) without extreme electrode breakdown voltages.

### 2.4 Qubit Manipulation, Universal Gates & Bloch-Sphere Mechanics
- **Bloch Sphere Rotations ($X$, $Y$, $Z$, $U3$):**
  - Driven by resonant VUV laser amplitude $\Omega_0(t)$ and carrier phase $\varphi$:  
    $\hat{H}_{\text{rot}} = \frac{\hbar\Delta}{2}\hat{\sigma}_z + \frac{\hbar\Omega(t)}{2}[\cos\varphi_{\text{drive}}\hat{\sigma}_x + \sin\varphi_{\text{drive}}\hat{\sigma}_y]$  
    *(Conversion note per p. 3: state-prep phase $\varphi_{\text{laser}}$ obeys $\varphi_{\text{drive}} = \varphi_{\text{laser}} + \pi \pmod{2\pi}$.)*
  - **Pauli-$X$ & $\sqrt{X}$ ($SX$):** $\varphi_{\text{drive}} = 0$. $X$ rotates $180^\circ$ around $\hat{x}$ ($\text{Bright }|0\rangle \leftrightarrow \text{Dark }|1\rangle$); $\sqrt{X}$ takes half the pulse time.
  - **Pauli-$Y$:** $\varphi_{\text{drive}} = \pi/2$ ($90^\circ$ DDS phase shift). Rotates $180^\circ$ around $\hat{y}$ ($\text{Bright }|0\rangle \leftrightarrow \text{Dark }|1\rangle$ with complex phase), identical to IonQ's $SU(2)$ Bloch algebra.
  - **Virtual-$Z$ ($Z, S, T, P(\phi)$):** Executed by shifting the FPGA/DDS digital local oscillator phase coordinate ($\Phi_{\text{LO}} \rightarrow \Phi_{\text{LO}} - \theta$). **Zero laser duration ($0.000\text{ }\mu\text{s}$)**, digital phase precision fidelity $F \approx 99.99999999\%$.
  - **Arbitrary Single-Qubit $U3(\theta, \phi, \lambda)$:** Synthesized universally using **at most 2 physical $\sqrt{X}$ pulses and 3 Virtual-$Z$ shifts**: $U3 \equiv Z_v(\phi) \cdot SX \cdot Z_v(\theta) \cdot SX^\dagger \cdot Z_v(\lambda)$.
- **Gate Operating Regimes & Timing in Dossier:**
  - *Conservative Bench VUV ($5.0\text{ mW}$, $w_0 = 1.50\text{ }\mu\text{m}$, $B_1 = 34.44\text{ G}$, $\Omega_0/2\pi = 3.938\text{ kHz}$):* $\tau_{\pi/2} = 63.48\text{ }\mu\text{s}$, $\tau_\pi = 126.97\text{ }\mu\text{s}$; 2Q MS gate $= 120\text{ }\mu\text{s}$ (electron-Raman assisted, $\Omega_{\text{eff}} \sim 100\text{ kHz}$) or $15.7\text{ ms}$ (direct unassisted VUV).
  - *High-Speed Error-Budget Target (300 K & Scaled QCCD):* $5\text{ }\mu\text{s}$ BB1-optimized 1Q gate; **$100\text{ }\mu\text{s}$ Radial-Stretch Mølmer–Sørensen 2Q gate** ($\hat{U}_{\text{MS}}(\pi/2) = \exp[-i(\pi/4)\hat{\sigma}_{1x}\hat{\sigma}_{2x}]$).
  - *Native Multi-Qubit Gates:* CNOT ($1\text{ MS} + \text{local rotations}$), Toffoli ($3\text{ MS} + 6\text{ 1Q}$ or $6\text{ CNOTs} + 7\text{ T}$), and $O(1)$-time Global $\text{MS}_n(\pi/2)$ generating $n$-qubit GHZ states in one bichromatic pulse.

### 2.5 Deep Red & Infrared QND Readout (Advantage over $\text{Yb}^+$ & $\text{Ba}^+$)
Because direct $148.4\text{ nm}$ emission emits only $\sim 1$ photon per $1{,}740\text{ s}$, ONQC uses **Hyperfine Electron-Cycling (Dehmelt Nuclear Shelving)**:
- **Optoelectronic Transitions (Visible Red & Infrared vs. UV):**
  - **Primary Cycling ($690.3\text{ nm}$, Deep Red):** $5f_{5/2} \leftrightarrow 6d_{3/2}$ ($\Gamma = 2\pi \times 1.82\text{ MHz}$, $\tau_{\text{elec}} = 87.4\text{ ns}$).
  - **IR Repump ($984.3\text{ nm}$, Near-IR):** Clears $6d_{3/2} \leftrightarrow 5f_{7/2}$ branching leakage.
  - **NIR Networking Shelf / Control ($1{,}088\text{ nm}$, Near-IR):** Low-loss fiber propagation ($\sim 1\text{ dB/km}$ vs. $> 100\text{ dB/km}$ for IonQ's $369.5\text{ nm}$ UV), zero UV fiber solarization, peak silicon SPAD/SNSPD quantum efficiency, and simple 1-stage Difference Frequency Generation (DFG) into the $1{,}550\text{ nm}$ telecom C-band—surpassing both $^{171}\text{Yb}^+$ ($369.5\text{ nm}$ UV) and $^{137}\text{Ba}^+$ ($493\text{ nm}$ blue).
- **Shelving Convention (Bright $|0\rangle$ vs. Dark $|1\rangle$):**
  - Hyperfine constants in $5f_{5/2}$ ($A_g = +62.2\text{ MHz}$, $B_g = +245\text{ MHz}$) shift to $A_m = -15.7\text{ MHz}$ in the isomer because nuclear moment flips sign ($+0.46\mu_N \rightarrow -0.07\mu_N$).
  - Net hyperfine frequency separation: **$\Delta\nu_{\text{HFS}} = 2\pi \times 520\text{ MHz} = 285.7 \times \Gamma$**.
  - Tuned to $|0\rangle$ ($I_g = 5/2^+$): **$4.08 \times 10^6\text{ photons/s}$ scattered ($\sim 41.6\text{–}93.5\text{ photons detected}$ in $1.0\text{ ms}$ with $\text{NA}=0.55$) $\rightarrow$ Bright**. State $|1\rangle$ ($I_m=3/2^+$) is detuned by $285.7$ linewidths $\rightarrow$ **Dark ($\sim 0.021\text{–}0.025\text{ counts/ms}$)**.
  - *(Note: Opposite computational labeling to IonQ's $|1\rangle=\text{Bright}$, following classical Dehmelt optical clock shelving; trivially software-inverted or re-detuned if needed.)*
- **Strict QND Proof & Readout Performance:**
  - Readout commutator $[\hat{H}_{\text{readout}}, \hat{\sigma}_z^{(\text{nucl})}] = 0$ (zero nuclear back-action).
  - With decision threshold $k_{\text{th}} = 4\text{ or }5$, Poisson overlap yields theoretical $F_{\text{readout}} > 99.999\%$ ($P_{\text{false dark}} < 10^{-14}\text{–}10^{-34}$, $P_{\text{false bright}} \sim 10^{-8}\text{–}10^{-11}$) and **practical single-shot fidelity $99.95\%\text{–}99.98\%$ in $1.0\text{ ms}$** ($10\text{–}50\times$ faster than neutral atoms). Optical state reset occurs in **$< 100\text{ }\mu\text{s}$** ($> 99.95\%$ purity).

### 2.6 Coherence ($T_1, T_2$), Fidelities & Neutral Atom Speed Comparison
| Parameter / Metric | Value in $^{229}\text{Th}^{3+}$ N-QCCD | Engineering Notes & Basis |
| :--- | :--- | :--- |
| **$T_1$ (Optical Isomer Mean Lifetime)** | **$\tau_{\text{rad}} = 1{,}740\text{ s}$ ($\sim 29\text{ min}$)** | Half-life $t_{1/2} = 1{,}206\text{ s}$ ($20.1\text{ min}$). IC completely forbidden. |
| **$T_1$ (Ground Spin Memory)** | **$> 7{,}932\text{ years}$ ($\alpha$-decay limit)** | Protected in $I_g = 5/2^+$ ZFOZ manifold; trap loss $> 48\text{–}100\text{ hrs}$. |
| **$T_2$ (Active Operation / XY8 + PDH)** | **$> 10\text{–}100\text{ s}$ (Optical) / Hours (Spin)** | With PDH lock ($\Delta\nu \le 1\text{–}10\text{ Hz}$) and compiler XY8 decoupling. |
| **$T_2$ (Cryo-XHV Storage Bays)** | **$> 1{,}000\text{ s}$ to Hours (Design Target)** | Optically baffled storage bays + $< 10^{-13}\text{ Torr}$ XHV eliminates scatter & collisions. |
| **Virtual-$Z$ Gate Fidelity** | **$99.99999999\%$** ($p = 10^{-10}$, $0\text{ ns}$) | Classical DDS phase frame shift. |
| **1-Qubit Gate Fidelity ($F_{1Q}$)** | **$99.99808\%\text{–}99.99833\%$** ($p_{1Q} = 1.67 \times 10^{-5}$) | BB1-protected ($O(\varepsilon^4)$ robustness to amplitude jitter); $5\text{–}63.5\text{ }\mu\text{s}$. |
| **2-Qubit Fidelity (300 K COM — Rejected)** | $98.29\%$ ($p_{2Q} = 1.71 \times 10^{-2}$) | Unmitigated COM heating ($\dot{\bar{n}} \approx 336\text{ quanta/s}$); documented as negative control only. |
| **2-Qubit Fidelity (Stretch Target / Cryo QCCD)** | **$99.9642\%$** ($p_{2Q} = 3.58 \times 10^{-4}$ in $100\text{ }\mu\text{s}$) | **Constant for arbitrary qubit count $N$** in QCCD (no mode crowding!). |
| **3Q & Multi-Qubit Circuit Fidelities** | Native Toffoli **$99.8826\%$**; 5Q-QFT **$99.2284\%$**; Global $\text{MS}_5$ **$99.9598\%$** | Independent-error product composition using Radial-Stretch parameters. |
| **Gate-to-Coherence Ratio ($T_1/\tau_{2Q}$)** | **$1.74 \times 10^7$** | Allows $\sim 100\text{–}1{,}000\times$ deeper circuits than neutral Rydberg atoms ($\sim 10^4\text{–}10^5$). |
| **ONQC vs. Neutral Atom Execution** | 2Q pulse slower ($100\text{ }\mu\text{s}$ vs $0.5\text{ }\mu\text{s}$); **Shuttling $50\text{–}100\times$ faster** ($20\text{–}50\text{ }\mu\text{s}$ vs $1\text{–}10\text{ ms}$); **Readout $10\text{–}50\times$ faster** ($1\text{ ms}$ vs $10\text{–}50\text{ ms}$) | **Zero ion loss** ($0.000\%$ vs $\sim 0.5\text{–}1\%$ Rydberg atom boil-off/gate). |

---

## 3. Prototype Design: Stretch Mode & Dual Vacuum Regimes

### 3.1 Radial/Axial Stretch-Mode Engineering (The Anomalous Heating Solution)
In a two-ion Coulomb crystal separated by $d_0 \approx 4.55\text{ }\mu\text{m}$ ($\nu_z = 1.71\text{ MHz}$, $-79.92\text{ dB}$ optical crosstalk bound) or $d_0 \approx 5.77\text{ }\mu\text{m}$ ($\nu_z = 1.20\text{ MHz}$, $-128.5\text{ dB}$ optical crosstalk), stray patch potentials from distant electrodes exert a nearly **uniform electric noise field** $\vec{E}_{\text{noise}}(t)$ on both ions:
- **COM Mode ($z_1 + z_2$, $\nu_{\text{COM}} = \nu_z$):** Forces add ($F_1 + F_2 = 2q\vec{E}_{\text{noise}}$). Couples 100% to ambient electrode noise, producing severe heating ($\sim 336\text{ quanta/s}$ at $300\text{ K}$) and failing fault-tolerance ($F = 98.29\%$).
- **Stretch Mode ($z_1 - z_2$, $\nu_{\text{stretch}} = \sqrt{3}\,\nu_z \approx 2.08\text{–}2.96\text{ MHz}$):** Forces subtract (**Common-Mode Rejection**: $F_1 - F_2 = 0$). Coupled with a spectral gap $> 1\text{ MHz}$ away from COM and selective bichromatic sideband detuning $\mu = \omega_0 \pm (\nu_{\text{stretch}} + \delta)$:
  - Targets a **$50\times$ heating suppression** ($336 \rightarrow 0.672\text{ quanta/s}$ at $300\text{ K}$), driving heating infidelity down to $3.37 \times 10^{-5}$ ($9.4\%$ of $p_{2Q} = 3.58 \times 10^{-4}$) and pushing $1\text{ Hz}$ VUV laser phase noise ($3.14 \times 10^{-4}$) to become the remaining engineering priority.

### 3.2 Dual-Tier Vacuum Prototypes: Cryogenic XHV vs. Room-Temperature UHV
1. **Tier 1 — Flagship Lab Prototype: Cryogenic XHV ($4.2\text{ K}$, $P < 10^{-13}\text{ to }10^{-14}\text{ Torr}$):**
   - **Mechanism:** Cryo-pumping condenses residual $\text{H}_2/\text{He}$, cutting background collisions to **$> 48\text{–}100\text{ hours}$ per event**.
   - **Heating:** Freezes electrode patch-potential fluctuators naturally to **$< 5\text{ phonons/s}$** ($R_q < 2.5\text{ nm}$ gold) even before mode-subtraction, securing $F_{2Q} \ge 99.92\%\text{–}99.964\%$.
2. **Tier 2 — Deployable Tactical Prototype: Room-Temp UHV ($300\text{ K}$, $P < 10^{-11}\text{ Torr}$):**
   - **Mechanism:** Non-magnetic Grade-5 Titanium or alumina ceramic package ($25 \times 25 \times 10\text{ mm}$ module) evacuated via passive **Non-Evaporable Getter (Zr-V-Fe alloy)** + **miniature sputter-ion pump**, eliminating heavy cryocoolers.
   - **Operating Strategy:** Combines $d = 120\text{ }\mu\text{m}$ ion height ($5.06\times$ reduction vs $80\text{ }\mu\text{m}$ under $1/d^4$ scaling) + surface barrier + **Radial-Stretch Mode** ($50\times$ suppression) to keep $F_{2Q} = 99.9642\%$ at ambient $300\text{ K}$.

---

## 4. Core QCCD Microarchitecture & Fault-Tolerant Error Correction

### 4.1 N-QCCD Zoning Layout
- **Zone 1 — Isotopic Loading & Ablation Zone:** $10\text{–}100\text{ ng}$ $^{229}\text{Th}$ metal/oxide on tantalum backing vaporized by pulsed Nd:YAG ($532/1064\text{ nm}$) and staged photoionization to $\text{Th}^{3+}$; optional $^{88}\text{Sr}^+ / ^{40}\text{Ca}^+$ oven for sympathetic motional cooling.
- **Zone 2 — Isolated Memory/Storage Bays:** Optically dark, $\mu$-metal shielded storage regions implementing compiler-injected **XY8 Dynamical Decoupling** and compiler synchronization `barrier` directives.
- **Zone 3 — 2-to-4 Ion Radial-Stretch Gate Zones:** Clean Coulomb pairs/quads with dedicated $148.38\text{ nm}$ VUV beam intersections, guaranteeing flat $99.9642\%$ 2Q fidelity independent of total processor qubit count $N$.
- **Zone 4 — Optically Baffled QND Readout Zone:** Deep-red ($690.3\text{ nm}$) + IR ($984.3\text{ nm}$) fluorescence collection isolated from storage bays to prevent stray-photon dephasing.
- **Zone 5 — Photonic Networking Interface:** $1{,}088\text{ nm}$ NIR / $690\text{ nm}$ fiber coupling $\rightarrow$ $50/50$ beam splitter $\rightarrow$ heralded remote entanglement ($p_{\text{link}} \sim 5 \times 10^{-3}$ design target).

### 4.2 Fault-Tolerant Quantum Error Correction (QEC) Pipeline
- **Controller:** Multi-channel $16\text{–}20\text{ bit}$ AWG/DAC DC transport + **Xilinx RFSoC FPGA** executing mid-circuit syndrome parity extraction and conditional feedforward feedback in **$< 1\text{ }\mu\text{s}$**.
- **Code Roadmap:**
  - *Tier 1 (Distance 3):* `[[7,1,3]]` **Steane Code** ($7$ data ions + repeated ancilla syndrome cycles).
  - *Tier 2 (Distance 5):* `[[17,1,5]]` **Color Code** ($17$ data ions + ancillas/routing).
  - *Tier 3 (High-Rate Scaling):* **Quantum LDPC (qLDPC)** leveraging all-to-all N-QCCD shuttling (design target: $12\text{–}20$ physical $\text{Th}^{3+}$ ions per logical qubit, contingent on full circuit-level syndrome simulations).

---

## 5. Upgraded Materials, Chip Defect Elimination, VUV & Control Laser Systems

### 5.1 Trap Chip Design & Defect / Heating Elimination
Because surface anomalous electric noise scales violently with ion-electrode distance ($S_E \propto d^{-4}$), the microfabricated planar/blade chip incorporates multi-layer defect elimination:
1. **Low-Loss Substrate:** High-resistivity float-zone intrinsic Silicon ($\rho > 20\text{ k}\Omega\cdot\text{cm}$, $\langle 100 \rangle$, permitting **embedded CMOS RF-grounding trench capacitors**) or monocrystalline $c$-plane Sapphire ($\alpha$-$\text{Al}_2\text{O}_3$) / fused silica ($10 \times 10 \times 0.5\text{ mm}$ envelope).
2. **High-Breakdown Dielectric Stack:** $2\text{–}5\text{ }\mu\text{m}$ thermal $\text{SiO}_2$ (breakdown $> 1{,}000\text{ V}$, $\tan\delta < 10^{-4}$ at $4\text{ K}$) + $\text{Si}_3\text{N}_4$ isolation barrier.
3. **Anti-Diffusion Metallurgy Stack:** $20\text{ nm}$ e-beam $\text{Ti}$ adhesion layer $\rightarrow$ **$50\text{ nm}$ Platinum ($\text{Pt}$) diffusion barrier** (prevents Ti electromigration/alloy contamination) $\rightarrow$ $4.0\text{ }\mu\text{m}$ cyanide-free **$99.999\%$ electroplated Gold ($\text{Au}$)** (or sputtered $\text{Al-Cu}$ / $\text{TiN}$ traces, monocrystalline Mo blades).
4. **Surface Defect & Patch-Potential Eradication:**
   - Elevated ion height **$d = 120\text{ }\mu\text{m}$** ($5.06\times$ gain over $80\text{ }\mu\text{m}$).
   - **Chemical Mechanical Polishing (CMP)** achieving surface RMS roughness **$R_q < 2.5\text{ nm}$**.
   - **In-situ $\text{Ar}^+$-ion plasma etching & UV-ozone cleaning** inside vacuum to strip hydrocarbons/adsorbates + candidate **monolayer graphene surface barrier** (targeting up to $100\times$ combined heating suppression).
5. **Solid-State Crystal Defect Control *(for Hybrid/Reference $\text{CaF}_2$ Cavity/Memory Standards)*:**
   - Bridgman-Stockbarger growth in pyrolytic carbon crucibles under **reactive $\text{CF}_4 + \text{Ar}$ scavenger atmosphere at $1420^\circ\text{C}$**, stripping VUV-blinding oxygen impurities ($\text{O}^{2-}$) below **$0.5\text{ ppm}$** ($\text{CaO} + \text{CF}_4 \rightarrow \text{CaF}_2 + \text{COF}_2\uparrow$).
   - Targets high-symmetry **$O_h$ cubic sites** ($V_{zz} = 0$, zero quadrupole broadening) and employs **$450^\circ\text{C}$ / 2-hr dry-$\text{N}_2$ thermal annealing** ($E_{\text{act}} \approx 0.8\text{ eV}$) to recombine $\sim 1{,}200$ Frenkel defects generated per $84.4\text{ keV}$ $\alpha$-recoil.

### 5.2 Upgraded VUV Optical Materials ($148.3821\text{ nm}$ Delivery)
Standard fused silica and BK7 absorb $100\%$ of $148\text{ nm}$ VUV light, while exposed Aluminum grows an opaque $\text{Al}_2\text{O}_3$ oxide layer in $< 100\text{ s}$. ONQC deploys strictly VUV-hardened optics:
- **Transmissive Viewports, Lenses & Hollow Waveguides:** Excimer-grade monocrystalline **$\text{MgF}_2$** ($E_{\text{gap}} = 12.3\text{ eV}$, cutoff $115\text{ nm}$), **$\text{CaF}_2$** ($11.8\text{ eV}$, cutoff $122\text{ nm}$), or **$\text{LiF}$**, targeting **$> 85\%$ transmission** at $148.38\text{ nm}$.
- **Quarter-Wave VUV AR Coatings:** $25.76\text{ nm}$ single-layer $\text{MgF}_2$ ($n \approx 1.44$), slashing per-surface reflection loss from $3.3\%$ down to **$< 0.4\%$**.
- **Protected High-Reflectors ($\text{Al} + \text{MgF}_2$):** $100\text{ nm}$ fast-evaporated Aluminum capped **in-situ without breaking vacuum** with $25.0\text{ nm}$ monocrystalline $\text{MgF}_2$ ($R \ge 91.5\%$, laser damage threshold $> 500\text{ mJ/cm}^2$), or alternating $\text{AlF}_3 / \text{LaF}_3$ dielectric stacks ($R > 92\%$).
- **Oxygen Exclusion:** All VUV paths enclosed in **high-vacuum tubes ($P < 10^{-6}\text{ mbar}$)** or **$99.9999\%$ ultra-pure $\text{N}_2$ purge** to completely avoid $\text{O}_2$ Schumann-Runge absorption bands.

### 5.3 Precision VUV, Control Laser, Readout & Shielding Hardware
- **Primary $148.3821\text{ nm}$ VUV Laser Engine:**
  - *Method A (CW/Pulsed Harmonic):* 4th-harmonic cascade from doubled Ti:Sapphire ($1038.67 \rightarrow 519.34 \rightarrow 259.67 \rightarrow 148.38\text{ nm}$) in **$\text{KBBF}$ ($\text{KBe}_2\text{BO}_3\text{F}_2$) or $\text{BaMgF}_4$** nonlinear fluoride crystals.
  - *Method B (Comb/HHG):* High-power Yb-fiber femtosecond frequency comb undergoing cavity-enhanced High-Harmonic Generation (HHG) in **Xenon gas**.
  - *Frequency Stabilization:* **Pound-Drever-Hall (PDH)** lock to an Ultra-Low-Expansion (ULE) or cryogenic Silicon reference cavity ($F > 50{,}000$), narrowing linewidth to **$\Delta\nu \le 1\text{–}10\text{ Hz}$** (eliminating the dominant phase-noise bottleneck).
- **Modulation, RF & Microwave Synthesis:**
  - Quartz / $\text{TeO}_2$ AOMs ($< 20\text{ ns}$ switching, $\pm 50\text{ MHz}$); $\text{LiNbO}_3$ EOMs.
  - $14$-bit $\ge 1\text{–}10\text{ GS/s}$ FPGA DDS phase/amplitude streaming; **BB1 & CORPSE** composite pulses; **Gaussian/Tukey** multi-tone MS envelopes.
  - $1\text{–}50\text{ MHz}$ Class-A RF coils (ground-spin gates) + $1\text{–}15\text{ GHz}$ microwave I/Q generators ($< -130\text{ dBc/Hz}$ phase noise at $10\text{ kHz}$ offset) + low-noise helical RF resonator ($20\text{–}50\text{ MHz}$, $100\text{–}450\text{ V}$).
- **Optoelectronic Readout Stack ($690.3\text{ / }984.3\text{ / }1{,}088\text{ nm}$):**
  - Diode lasers at $690.3\text{ nm}$ (cooling/readout), $984.3\text{ nm}$ (repump), and $1{,}088\text{ nm}$ (fiber networking).
  - In-vacuo $\text{NA} = 0.55$ aspheric lens ($8.24\%$ solid angle) $\rightarrow$ $690 \pm 1\text{ nm}$ bandpass filter ($\text{OD} > 6$) + confocal pinhole $\rightarrow$ cooled SPAD-array / EMCCD / solar-blind PMT ($\text{QE} \ge 35\text{–}85\%$, dark count $< 20\text{ cps}$) $\rightarrow$ real-time TDC & Xilinx FPGA discriminator.
- **Cryogenic Interconnects & Magnetic Shielding:**
  - **Triple-layer $\mu$-metal passive enclosure** ($> 99.99\%$ magnetic attenuation target) + 3-axis Helmholtz coils calibrated to the ZFOZ clock bias $B_0$.
  - Semi-rigid CuNi/BeCu ($300\text{ K} \rightarrow 4\text{ K}$) and superconducting $\text{NbTi}$ coaxial lines with **$20\text{ dB}$ ($40\text{ K}$) and $30\text{ dB}$ ($4\text{ K}$) thermalized attenuators** to block $300\text{ K}$ thermal noise photons.

---

## 6. Critical Open Engineering Validation Gates (DARPA IV&V Priorities)
As identified in the Technical Addendum (pp. 8–9), the transition from analytical design to Stage A/B hardware demonstration locks around seven experimental milestones:
1. Measure and lock the exact isolated trapped-$^{229}\text{Th}^{3+}$ VUV transition offset relative to the $\text{CaF}_2$ comb value ($2{,}020.407384335\text{ THz}$).
2. Benchmark radial-stretch vs. COM anomalous heating rates ($\dot{\bar{n}}$) vs. ion height ($80\text{–}120\text{ }\mu\text{m}$), $4.2\text{ K}$ vs. $300\text{ K}$, and CMP/Ar-plasma/graphene surface treatments.
3. Independently validate VUV laser linewidth ($\Delta\nu \le 1\text{ Hz}$ PDH target) and BB1/CORPSE pulse-area stabilization ($\varepsilon < 1.2\%$).
4. Quantify $5f^1$ off-resonant electron scattering and $1.0\text{ ms}$ QND state discrimination back-action.
5. Verify transport-induced heating across QCCD shuttling junctions ($p_{\text{swap}} \sim 5 \times 10^{-5}$ target).
6. Execute Quantum State Tomography (QST, $|\Phi^+\rangle$ FID $\ge 99.9\%$) and randomized benchmarking to replace independent-error products with full correlated circuit noise models.
7. Demonstrate Stage-1 Steane `[[7,1,3]]` syndrome extraction + $< 1\text{ }\mu\text{s}$ FPGA feedback loop before scaling to `[[17,1,5]]` and qLDPC logical blocks.
