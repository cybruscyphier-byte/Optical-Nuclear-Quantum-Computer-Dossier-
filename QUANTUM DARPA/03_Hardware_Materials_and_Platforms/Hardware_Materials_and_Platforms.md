# Hardware Materials & Physical Platforms for $^{229}\text{Th}$ Processors

**Module:** 03_Hardware_Materials_and_Platforms  
**Document:** Hardware_Materials_and_Platforms.md  
**Scope:** Substrate Chemistry, Crystal Growth, Ion Trap Engineering, and Radiation Hardening

---

## 1. Platform Evaluation: Trapped Ions vs. Solid-State Host Crystals

Building a nuclear quantum processor using Thorium-229 requires selecting or hybridizing two physical architectures:

```
Platform Architecture Trade Space:
+-----------------------------------+-----------------------------------+
|     Trapped Ions (229Th 3+)       | Solid-State Crystals (CaF2:229Th) |
+-----------------------------------+-----------------------------------+
| * Ultimate Fidelity (F > 99.99%)  | * Massive Qubit Density (10^15/mm3|
| * Zero Inhomogeneous Broadening   | * Macroscopic Signal-to-Noise     |
| * Phonon-Mediated Entanglement    | * Monolithic SWaP-C Advantage     |
| * Requires UHV & Laser Cooling    | * Requires Inhomogeneity Shifting |
+-----------------------------------+-----------------------------------+
```

---

## 2. Platform A: Trapped Ion Architecture ($^{229}\text{Th}^{3+}$)

### 2.1 Why the Triply-Ionized State ($\text{Th}^{3+}$)?
- **Electronic Configuration:** $[\text{Rn}] 5f^1$. A single valence electron outside an inert Radon core provides hydrogen-like, easily addressable optical transitions ($5f_{5/2} \leftrightarrow 6d_{3/2}$, $7s_{1/2} \leftrightarrow 7p_{1/2}$).
- **Absolute Internal Conversion Suppression:** The ionization energy of $\text{Th}^{3+}$ is $\approx 28.8\text{ eV}$. Because this is vastly larger than the isomer energy ($8.36\text{ eV}$), decay via internal conversion is strictly forbidden by energy conservation.

### 2.2 Trap Geometries & Materials
1. **Segmented Blade Paul Traps:**
   - *Electrodes:* Ultra-pure gold-coated titanium or monocrystalline molybdenum to suppress patch potentials.
   - *RF Drive:* Frequency $\Omega_{\text{RF}} / 2\pi \approx 20 - 40\text{ MHz}$, peak voltage $V_{\text{RF}} \approx 200 - 800\text{ V}$.
   - *Secular Trap Frequencies:* Axial $\omega_z / 2\pi \approx 0.5 - 2\text{ MHz}$; Radial $\omega_r / 2\pi \approx 2 - 5\text{ MHz}$.
2. **Vacuum Envelope:**
   - Monolithic titanium or 316L stainless steel ultra-high vacuum (UHV) chamber operating at base pressure $P < 5 \times 10^{-11}\text{ mbar}$ (or cryogenic $4\text{ K}$ UHV at $P < 10^{-14}\text{ mbar}$) to eliminate collisions with background gas.

---

## 3. Platform B: Solid-State Doped Crystal Architecture

### 3.1 Host Crystal Selection Criteria
To preserve the nuclear isomeric coherence, the host crystal must satisfy three physical bounds:
1. **Bandgap Threshold ($E_{\text{gap}} > 8.36\text{ eV}$):** To prevent spontaneous internal conversion into host conduction electrons.
2. **Optical Transparency at $148.38\text{ nm}$:** To allow deep VUV laser penetration without bulk absorption.
3. **Low Nuclear Spin Noise:** Host lattice nuclei should ideally have zero nuclear spin ($I = 0$) to eliminate superhyperfine magnetic dephasing.

| Host Material | Bandgap ($E_{\text{gap}}$) | VUV Cutoff ($\lambda_{\text{cut}}$) | Host Nuclear Spin Environment | Suitability |
| :--- | :--- | :--- | :--- | :--- |
| **$\text{CaF}_2$** (Calcium Fluoride) | $11.8\text{ eV}$ | $\approx 122\text{ nm}$ | $^{40}\text{Ca}$ ($I=0, 96.9\%$), $^{19}\text{F}$ ($I=1/2, 100\%$) | **Baseline standard**; easy doping, high optical quality. |
| **$\text{LiSrAlF}_6$** (LiSAF) | $11.5\text{ eV}$ | $\approx 116\text{ nm}$ | Mixed spins ($^7\text{Li}, ^{19}\text{F}, ^{27}\text{Al}$) | Excellent for anisotropic quadrupole splitting. |
| **$\text{MgF}_2$** (Magnesium Fluoride) | $12.3\text{ eV}$ | $\approx 115\text{ nm}$ | $^{24,26}\text{Mg}$ ($I=0, 90\%$), $^{19}\text{F}$ ($I=1/2$) | Highest bandgap, excellent birefringence control. |

### 3.2 Radiation Damage & Self-Irradiation Mitigation
- $^{229}\text{Th}$ decays by $\alpha$-emission ($E_\alpha \approx 4.8\text{ MeV}$, recoil daughter $^{225}\text{Ra}$ at $E_{\text{recoil}} \approx 84\text{ keV}$, half-life $t_{1/2} = 7932\text{ years}$).
- In a crystal doped with $10^{15}\text{ cm}^{-3}$, $\alpha$-damage creates Frenkel defect pairs and color centers over years.
- **Mitigation Protocols:**
  - *Cryogenic Operation ($4\text{ K} - 77\text{ K}$):* Freezes vacancy migration.
  - *Periodic Thermal Annealing ($400^\circ\text{C}$):* Recovers crystal lattice order and bleaches color centers.
  - *Ultra-Dilute Doping ($10^{13} - 10^{14}\text{ cm}^{-3}$):* Maintains $> 99.99\%$ undamaged lattice volume over 10-year mission lifetimes.

---

## 4. Optical Materials & VUV Delivery Elements

At $148\text{ nm}$, standard silica and BK7 glasses are completely opaque. Specialized materials are strictly required:
1. **Viewports & Lenses:** High-purity excimer-grade monocrystalline **$\text{MgF}_2$** or **$\text{LiF}$** (transmission $> 75\%$ at $148\text{ nm}$).
2. **Dielectric High-Reflector Mirrors:** Alternating quarter-wave stacks of $\text{AlF}_3$ and $\text{LaF}_3$ or protected Aluminum with a thin $\text{MgF}_2$ overcoat ($\mathcal{R} > 92\%$ at $148.4\text{ nm}$).
