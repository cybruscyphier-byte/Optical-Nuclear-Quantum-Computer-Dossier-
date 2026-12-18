# Nuclear Qubit Encoding & System Hamiltonian for $^{229}\text{Th}$

**Module:** 01_Nuclear_Physics_and_Qubit_Encoding  
**Classification:** Foundational Theory & Mathematical Proof  
**Target:** Nuclear Quantum Information Processing

---

## 1. Physical Basis States and Quantum Manifolds

The nucleus of Thorium-229 ($^{229}\text{Th}$) possesses a uniquely dense spectrum of low-energy nuclear angular momentum states. The quantum computational Hilbert space is constructed from two primary manifolds:

```
Energy (eV)
   ^
   |
   |                                 |229m Th> Isomeric Manifold
8.36 eV -------------------------    (I_m = 3/2+,  Nilsson: 3/2+[631])
   |     m_I' = -3/2, -1/2, +1/2, +3/2
   |     tau_rad ~ 10^3 - 10^4 s,  mu_m = -0.07 mu_N,  Q_m = +1.8 e*b
   |
   |     ^
   |     |   VUV Laser Transition: lambda = 148.3821 nm (nu = 2020.4 THz)
   |     v   Natural Linewidth: Delta_nu ~ 10^-4 Hz (Q ~ 2 x 10^19)
   |
0.00 eV -------------------------    |229g Th> Ground Manifold
         m_I = -5/2, -3/2, -1/2,     (I_g = 5/2+,  Nilsson: 5/2+[633])
               +1/2, +3/2, +5/2      Stable (t_1/2 = 7932 yr alpha), mu_g = +0.46 mu_N, Q_g = +3.15 e*b
```

---

## 2. Qubit Encoding Paradigms

We formalize two complementary encoding paradigms within the $^{229}\text{Th}$ Hilbert space:

### Paradigm A: The Optical Isomer Qubit (VUV Transition)
The computational basis spans the ground and isomeric nuclear states:
$$|0\rangle_O \equiv \left| ^{229\text{g}}\text{Th}, \, I_g = \frac{5}{2}, \, m_I = +\frac{1}{2} \right\rangle$$
$$|1\rangle_O \equiv \left| ^{229\text{m}}\text{Th}, \, I_m = \frac{3}{2}, \, m_I' = +\frac{1}{2} \right\rangle$$
- **Transition Frequency:** $\omega_O / 2\pi = \nu_0 \approx 2020.4\text{ THz}$ ($\lambda \approx 148.3821\text{ nm}$).
- **Coupling Operator:** Magnetic dipole ($M1$) with weak electric quadrupole ($E2$) admixture.
- **Advantage:** Direct optical manipulation with VUV lasers; optical clock-level frequency selectivity.

### Paradigm B: The Ground Nuclear Spin Qubit (RF / Raman Driven)
The computational basis is embedded entirely within the sub-levels of the nuclear ground state manifold ($I_g = 5/2^+$):
$$|0\rangle_S \equiv \left| ^{229\text{g}}\text{Th}, \, I_g = \frac{5}{2}, \, m_I = +\frac{1}{2} \right\rangle$$
$$|1\rangle_S \equiv \left| ^{229\text{g}}\text{Th}, \, I_g = \frac{5}{2}, \, m_I = -\frac{1}{2} \right\rangle$$
*(Or in atomic/ionic systems, the field-insensitive "clock" states: $|F = I \pm J, \, m_F = 0\rangle$)*
- **Transition Frequency:** $\omega_S / 2\pi = \nu_Z \approx \gamma_n B_0 \sim 1 - 50\text{ MHz}$ (RF domain).
- **Advantage:** Infinite radiative lifetime ($T_1 \to \infty$); complete immunity to optical decay; ideal for long-term quantum memory registers.

---

## 3. Complete System Hamiltonian

The unperturbed Hamiltonian of a $^{229}\text{Th}$ ion or doped nucleus subject to a static quantization magnetic field $\mathbf{B}_0 = B_0 \hat{\mathbf{z}}$ and an electric field gradient (EFG) tensor is:

$$\hat{H}_{\text{static}} = \hat{H}_{\text{isomer}} + \hat{H}_{\text{Zeeman}} + \hat{H}_{\text{Quadrupole}} + \hat{H}_{\text{HFS}}$$

### 3.1 Isomer Separation Energy
$$\hat{H}_{\text{isomer}} = \hbar \omega_0 \, |1\rangle_O \langle 1|_O$$
where $\hbar \omega_0 = 8.35574(3)\text{ eV}$.

### 3.2 Nuclear Zeeman Interaction
$$\hat{H}_{\text{Zeeman}} = - g_I \mu_N \, \hat{\mathbf{I}} \cdot \mathbf{B}_0 = - g_I \mu_N B_0 \hat{I}_z$$
where:
- For Ground state ($I = 5/2$): $g_{I,g} = \frac{\mu_g}{I_g \mu_N} = \frac{+0.46}{2.5} \approx +0.184$
- For Isomer state ($I = 3/2$): $g_{I,m} = \frac{\mu_m}{I_m \mu_N} = \frac{-0.07}{1.5} \approx -0.0467$
The Larmor precession frequency is:
$$\omega_L = \frac{g_I \mu_N B_0}{\hbar}$$

### 3.3 Electric Quadrupole Interaction ($\hat{H}_{\text{Quadrupole}}$)
In anisotropic crystal hosts ($\text{LiCaAlF}_6$) or deformed sites, the nuclear electric quadrupole moment $Q$ couples to the electric field gradient tensor $V_{ij} = \frac{\partial^2 V}{\partial x_i \partial x_j}$:
$$\hat{H}_Q = \frac{e Q V_{zz}}{4I(2I-1)} \left[ 3 \hat{I}_z^2 - \hat{\mathbf{I}}^2 + \eta \left( \hat{I}_x^2 - \hat{I}_y^2 \right) \right]$$
where $V_{zz}$ is the principal electric field gradient and $\eta = \frac{V_{xx} - V_{yy}}{V_{zz}}$ is the asymmetry parameter ($0 \le \eta \le 1$).

### 3.4 Hyperfine Interaction (For Ionic Platforms $\text{Th}^{3+}$)
Coupling between the nuclear spin $\hat{\mathbf{I}}$ and the unpaired valence electron angular momentum $\hat{\mathbf{J}}$ ($5f^1$ in $^{229}\text{Th}^{3+}$):
$$\hat{H}_{\text{HFS}} = A \, (\hat{\mathbf{I}} \cdot \hat{\mathbf{J}}) + B \, \frac{3(\hat{\mathbf{I}} \cdot \hat{\mathbf{J}})^2 + \frac{3}{2}(\hat{\mathbf{I}} \cdot \hat{\mathbf{J}}) - I(I+1)J(J+1)}{2I(2I-1)J(2J-1)}$$
This coupling enables the **electron shell to serve as a fast quantum actuator** for controlling and measuring the shielded nuclear spin.

---

## 4. Time-Dependent Drive Hamiltonian (Universal Control)

Coherent quantum control is applied via an oscillating transverse field (either a coherent VUV laser for the optical qubit or an RF magnetic field for the spin qubit):

$$\hat{H}_{\text{drive}}(t) = - \hat{\boldsymbol{\mu}}_n \cdot \mathbf{B}_1(t) - \hat{\mathbf{d}}_n \cdot \mathbf{E}_{\text{VUV}}(t)$$

Expanding in the rotating wave approximation (RWA) with respect to the qubit transition frequency $\omega_q$:
$$\mathbf{B}_1(t) = B_1(t) \left[ \cos(\omega t + \phi) \hat{\mathbf{x}} + \sin(\omega t + \phi) \hat{\mathbf{y}} \right]$$

Transforming into the rotating frame at drive frequency $\omega$:
$$\hat{H}_{\text{rot}} = \frac{\hbar \Delta}{2} \hat{\sigma}_z + \frac{\hbar \Omega(t)}{2} \left[ \cos\phi \, \hat{\sigma}_x + \sin\phi \, \hat{\sigma}_y \right]$$

Where:
- $\Delta = \omega_q - \omega$ is the drive detuning.
- $\Omega(t) = \frac{\langle 0 | \hat{H}_{\text{int}} | 1 \rangle}{\hbar}$ is the **Rabi frequency**.
- $\phi$ is the controllable carrier phase of the drive source.
- $\hat{\sigma}_x = |0\rangle\langle 1| + |1\rangle\langle 0|$, $\hat{\sigma}_y = -i|0\rangle\langle 1| + i|1\rangle\langle 0|$, $\hat{\sigma}_z = |0\rangle\langle 0| - |1\rangle\langle 1|$.

On resonance ($\Delta = 0$), this Hamiltonian reduces to the generator of arbitrary single-qubit rotations:
$$\hat{H}_{\text{rot}} = \frac{\hbar \Omega(t)}{2} \left[ \cos\phi \, \hat{\sigma}_x + \sin\phi \, \hat{\sigma}_y \right]$$
Integration over pulse duration $\tau$ yields the rotation angle:
$$\theta = \int_0^\tau \Omega(t') dt'$$
This forms the exact physical foundation for our single-qubit gate synthesis.
