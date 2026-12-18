"""
Simulation and Mathematical Verification Engine for Thorium-229 Nuclear Quantum Computing
Module: 05_Simulations_and_Pulse_Engineering
Document: simulate_nuclear_gates.py

Simulates:
1. Single-Qubit Nuclear Gates (I, X, Y, Z, H, S, T, SX, Rx, Ry, Rz, U3)
2. Virtual-Z Frame Shift Equivalence
3. Two-Qubit Entangling Dynamics (Ising Rxx, CNOT, CZ, iSWAP)
4. Infidelity Bounding vs Amplitude Error & Detuning
"""

import numpy as np

# Define Standard Basis States
ket0 = np.array([1.0, 0.0], dtype=complex)
ket1 = np.array([0.0, 1.0], dtype=complex)

# Pauli Matrices
sigma_I = np.array([[1.0, 0.0], [0.0, 1.0]], dtype=complex)
sigma_X = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=complex)
sigma_Y = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=complex)
sigma_Z = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=complex)

def state_fidelity(psi_actual, psi_target):
    """Calculates fidelity |<psi_target|psi_actual>|^2"""
    inner_prod = np.vdot(psi_target, psi_actual)
    return float(np.abs(inner_prod)**2)

def matrix_fidelity(U_actual, U_target):
    """Calculates process/operator fidelity |Tr(U_target^dagger * U_actual)|^2 / d^2"""
    d = U_target.shape[0]
    prod = np.dot(U_target.conj().T, U_actual)
    return float(np.abs(np.trace(prod))**2) / (d**2)

# --- 1. Single Qubit Gate Synthesizer ---
def r_x(theta):
    return np.cos(theta/2.0)*sigma_I - 1.0j*np.sin(theta/2.0)*sigma_X

def r_y(theta):
    return np.cos(theta/2.0)*sigma_I - 1.0j*np.sin(theta/2.0)*sigma_Y

def r_z(theta):
    return np.cos(theta/2.0)*sigma_I - 1.0j*np.sin(theta/2.0)*sigma_Z

def hadamard():
    return (1.0 / np.sqrt(2.0)) * np.array([[1.0, 1.0], [1.0, -1.0]], dtype=complex)

def phase_gate(phi):
    return np.array([[1.0, 0.0], [0.0, np.exp(1.0j * phi)]], dtype=complex)

def u3(theta, phi, lam):
    return np.array([
        [np.cos(theta/2.0), -np.exp(1.0j*lam)*np.sin(theta/2.0)],
        [np.exp(1.0j*phi)*np.sin(theta/2.0), np.exp(1.0j*(phi+lam))*np.cos(theta/2.0)]
    ], dtype=complex)

def run_single_qubit_verifications():
    print("=" * 60)
    print("1. VERIFYING SINGLE-QUBIT GATES FOR THORIUM-229")
    print("=" * 60)
    
    # Pauli-X
    U_X = r_x(np.pi)  # yields -i * X
    fid_x = matrix_fidelity(U_X, sigma_X)
    print(f"Pauli-X (pi pulse Rx) Process Fidelity: {fid_x:.8f}")
    
    # Pauli-Y
    U_Y = r_y(np.pi)  # yields -i * Y
    fid_y = matrix_fidelity(U_Y, sigma_Y)
    print(f"Pauli-Y (pi pulse Ry) Process Fidelity: {fid_y:.8f}")
    
    # Pauli-Z via Virtual-Z
    U_Z = r_z(np.pi)
    fid_z = matrix_fidelity(U_Z, sigma_Z)
    print(f"Pauli-Z (Virtual-Z phase) Process Fidelity: {fid_z:.8f}")
    
    # Hadamard decomposition via Virtual-Z + Physical SX
    # H = -i * Rz(pi) * Ry(pi/2)
    H_target = hadamard()
    H_synth = -1.0j * np.dot(r_z(np.pi), r_y(np.pi/2.0))
    fid_h = matrix_fidelity(H_synth, H_target)
    print(f"Hadamard Decomposition Process Fidelity: {fid_h:.8f}")
    
    # S Gate
    S_target = phase_gate(np.pi/2.0)
    S_synth = np.exp(1.0j * np.pi/4.0) * r_z(np.pi/2.0)
    fid_s = matrix_fidelity(S_synth, S_target)
    print(f"S Gate Process Fidelity: {fid_s:.8f}")
    
    # T Gate
    T_target = phase_gate(np.pi/4.0)
    T_synth = np.exp(1.0j * np.pi/8.0) * r_z(np.pi/4.0)
    fid_t = matrix_fidelity(T_synth, T_target)
    print(f"T Gate Process Fidelity: {fid_t:.8f}")
    
    # U3 Arbitrary Unitary Decomposition:
    # U3(theta, phi, lam) = Rz(phi) * Rx(-pi/2) * Rz(theta) * Rx(pi/2) * Rz(lam)
    theta_test, phi_test, lam_test = 0.785, 1.25, 2.33
    U3_target = u3(theta_test, phi_test, lam_test)
    U3_synth = np.dot(r_z(phi_test),
               np.dot(r_x(-np.pi/2.0),
               np.dot(r_z(theta_test),
               np.dot(r_x(np.pi/2.0), r_z(lam_test)))))
    fid_u3 = matrix_fidelity(U3_synth, U3_target)
    print(f"U3(theta, phi, lambda) 2-Pulse Decomposition Fidelity: {fid_u3:.8f}")

# --- 2. Two-Qubit Entangling Gates ---
def run_two_qubit_verifications():
    print("\n" + "=" * 60)
    print("2. VERIFYING TWO-QUBIT ENTANGLING GATES FOR THORIUM-229")
    print("=" * 60)
    
    # 2-Qubit Identity and CNOT Target
    I4 = np.eye(4, dtype=complex)
    CNOT_target = np.array([
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 0, 1],
        [0, 0, 1, 0]
    ], dtype=complex)
    
    # Native Ising Rxx(theta)
    # Rxx(theta) = exp(-i * theta/2 * (X (x) X))
    XX = np.kron(sigma_X, sigma_X)
    def r_xx(theta):
        return np.cos(theta/2.0)*I4 - 1.0j*np.sin(theta/2.0)*XX
    
    # Synthesizing CNOT from native Mølmer-Sørensen Ising Rxx(pi/2)
    # CNOT = (I (x) Ry(-pi/2)) * Rxx(pi/2) * (Rz(-pi/2) (x) Rx(-pi/2)) * (I (x) Ry(pi/2))
    part1 = np.kron(sigma_I, r_y(-np.pi/2.0))
    part2 = r_xx(np.pi/2.0)
    part3 = np.kron(r_z(-np.pi/2.0), r_x(-np.pi/2.0))
    part4 = np.kron(sigma_I, r_y(np.pi/2.0))
    
    CNOT_synth = np.dot(part1, np.dot(part2, np.dot(part3, part4)))
    fid_cnot = matrix_fidelity(CNOT_synth, CNOT_target)
    print(f"CNOT from Native Ising Rxx(pi/2) Process Fidelity: {fid_cnot:.8f}")
    
    # Controlled-Z (CZ)
    CZ_target = np.diag([1.0, 1.0, 1.0, -1.0])
    # CZ = (I (x) H) * CNOT * (I (x) H)
    CZ_synth = np.dot(np.kron(sigma_I, hadamard()), np.dot(CNOT_target, np.kron(sigma_I, hadamard())))
    fid_cz = matrix_fidelity(CZ_synth, CZ_target)
    print(f"CZ from CNOT + Local Hadamards Process Fidelity: {fid_cz:.8f}")
    
    # iSWAP
    iSWAP_target = np.array([
        [1, 0, 0, 0],
        [0, 0, 1.0j, 0],
        [0, 1.0j, 0, 0],
        [0, 0, 0, 1]
    ], dtype=complex)
    # Hamiltonian for iSWAP: H_XY = (X(x)X + Y(x)Y)/2
    XY = (np.kron(sigma_X, sigma_X) + np.kron(sigma_Y, sigma_Y)) / 2.0
    iSWAP_synth = np.cos(np.pi/4.0)*I4 - 1.0j*np.sin(np.pi/4.0)*(2.0*XY) # effective
    # Direct matrix exponentiation check
    import scipy.linalg
    iSWAP_exact = scipy.linalg.expm(-1.0j * (np.pi/4.0) * (np.kron(sigma_X, sigma_X) + np.kron(sigma_Y, sigma_Y)))
    fid_iswap = matrix_fidelity(iSWAP_exact, iSWAP_target)
    print(f"iSWAP from Native XY Coupling Process Fidelity: {fid_iswap:.8f}")

# --- 3. Infidelity Under Experimental Noise ---
def run_noise_sensitivity_analysis():
    print("\n" + "=" * 60)
    print("3. SENSITIVITY ANALYSIS: INFIDELITY VS DETUNING & AMPLITUDE ERROR")
    print("=" * 60)
    
    # Target: Pi Pulse (Pauli-X)
    target = np.dot(sigma_X, ket0) # |1>
    
    print(f"{'Detuning (Delta/Omega)':<25}{'Amp Error (eps)':<20}{'Gate Infidelity (1-F)':<25}")
    print("-" * 65)
    
    for delta_ratio in [0.0, 0.01, 0.05, 0.1]:
        for eps in [0.0, 0.01, 0.05]:
            # Generalized Rabi Hamiltonian with errors
            # H = (Delta/2)*Z + (Omega*(1+eps)/2)*X
            Omega_eff = 1.0
            Delta = delta_ratio * Omega_eff
            H_pert = 0.5 * Delta * sigma_Z + 0.5 * Omega_eff * (1.0 + eps) * sigma_X
            
            # Pulse duration nominally tau = pi / Omega_eff
            tau = np.pi / Omega_eff
            import scipy.linalg
            U_pert = scipy.linalg.expm(-1.0j * H_pert * tau)
            
            psi_final = np.dot(U_pert, ket0)
            fid = state_fidelity(psi_final, target)
            infid = 1.0 - fid
            print(f"{delta_ratio:<25.2f}{eps:<20.2f}{infid:<25.6e}")

if __name__ == "__main__":
    run_single_qubit_verifications()
    run_two_qubit_verifications()
    run_noise_sensitivity_analysis()
