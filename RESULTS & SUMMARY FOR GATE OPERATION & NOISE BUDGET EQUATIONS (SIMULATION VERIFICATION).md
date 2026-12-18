# GATE OPERATION & NOISE BUDGET EQUATIONS (SIMULATION VERIFICATION)

## Consolidated verification summary

- Items run: `20`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `PASS`: 7 items
- `SUPPORTED_FORMULA`: 13 items

## Item results

### Debye-Waller Rabi Attenuation

- Item ID: `debye_waller`
- Formula or requirement: `Omega_n=Omega0 exp(-eta^2/2)L_n^0(eta^2)`
- Status: `PASS`
- attenuation_n0: `0.9952523291880029`
- eta_stretch: `0.09756`
- formula: `Omega_n=Omega0*exp(-eta^2/2)*L_n^0(eta^2)`
- n: `0`
- omega_n0_hz: `3918.9553340271395`

### Initial Thermal Motion Infidelity

- Item ID: `thermal_infidelity`
- Formula or requirement: `eps_thermal=(pi^2/4)*eta^4*nbar*(nbar+1)`
- Status: `PASS`
- calibration_infidelity: `6.168502750680848e-07`
- engineering_two_qubit_target_infidelity: `0.00035799999999996945`
- heating_infidelity: `3.36e-05`
- target_pass: `True`
- thermal_infidelity: `1.173508457818114e-05`
- total_model_infidelity: `4.595193485324922e-05`

### Molmer-Sorensen Interaction Hamiltonian

- Item ID: `ms_hamiltonian`
- Formula or requirement: `H_MS = hbar*eta*Omega/2*(sx1+sx2)*(a e^-idt+a^dag e^idt)`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_hamiltonian'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `H_MS = hbar*eta*Omega/2*(sx1+sx2)*(a e^-idt+a^dag e^idt)`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Motional Heating Infidelity

- Item ID: `heating_infidelity`
- Formula or requirement: `eps_heat=0.5*n_dot*tau_MS`
- Status: `PASS`
- calibration_infidelity: `6.168502750680848e-07`
- engineering_two_qubit_target_infidelity: `0.00035799999999996945`
- heating_infidelity: `3.36e-05`
- target_pass: `True`
- thermal_infidelity: `1.173508457818114e-05`
- total_model_infidelity: `4.595193485324922e-05`

### MS Geometric Phase Entangling Condition

- Item ID: `ms_geometric_phase`
- Formula or requirement: `delta=2*sqrt(K)*eta*Omega`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_geometric'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `delta=2*sqrt(K)*eta*Omega`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### MS Loop Closure Condition

- Item ID: `ms_loop_closure`
- Formula or requirement: `delta*tau_MS=2*pi*K`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_loop'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `delta*tau_MS=2*pi*K`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### MS Native 2-Qubit Gate Time

- Item ID: `ms_gate_time`
- Formula or requirement: `tau_MS=2*pi*K/delta=pi*sqrt(K)/(eta*Omega)`
- Status: `PASS`
- effective_rabi_hz: `100000.0`
- engineering_tau_ms_s: `9.999999999999999e-05`
- eta: `0.09756`
- tau_ms_s: `5.1250512505125055e-05`

### MS Phase-Space Trajectory

- Item ID: `ms_phase_trajectory`
- Formula or requirement: `alpha(t)=eta*Omega/(2*delta)*(exp(i*delta*t)-1)`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_alpha'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `alpha(t)=eta*Omega/(2*delta)*(exp(i*delta*t)-1)`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### MS Residual Displacement Null

- Item ID: `ms_residual_displacement`
- Formula or requirement: `alpha_m(tau_MS)=0 for all modes`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_residual'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `alpha_m(tau_MS)=0 for all modes`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### MS Target Coupling Matrix

- Item ID: `ms_coupling_matrix`
- Formula or requirement: `Phi_ij(tau_MS)=theta_ij/2`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ms_coupling'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `Phi_ij(tau_MS)=theta_ij/2`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Off-Resonant Carrier Excitation

- Item ID: `carrier_excitation`
- Formula or requirement: `eps_carrier=Omega^2/(2*omega_m^2)`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'carrier_excitation'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `eps_carrier=Omega^2/(2*omega_m^2)`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Pulse Calibration / Intensity Drift Error

- Item ID: `calibration_error`
- Formula or requirement: `eps=(pi^2/16)*(DeltaOmega/Omega)^2`
- Status: `PASS`
- calibration_infidelity: `6.168502750680848e-07`
- engineering_two_qubit_target_infidelity: `0.00035799999999996945`
- heating_infidelity: `3.36e-05`
- target_pass: `True`
- thermal_infidelity: `1.173508457818114e-05`
- total_model_infidelity: `4.595193485324922e-05`

### Single-Qubit Pulse Duration

- Item ID: `pi_pulse`
- Formula or requirement: `tau_pi=pi/Omega_1Q`
- Status: `PASS`
- bb1_pi_pulse_s: `4.9999999999999996e-06`
- omega_hz: `3937.65`
- target_bb1_fidelity: `0.9999833`
- tau_pi_s: `0.00012697928967785355`

### Single-Qubit Unitary Evolution

- Item ID: `single_qubit_unitary`
- Formula or requirement: `R(theta,phi)=exp(-i theta/2(cos phi sx+sin phi sy))`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'single_qubit'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `R(theta,phi)=exp(-i theta/2(cos phi sx+sin phi sy))`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Spectator Motional Mode Crosstalk

- Item ID: `spectator_crosstalk`
- Formula or requirement: `sum|alpha_m|^2 for m!=gate`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `sum|alpha_m|^2 for m!=gate`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Spin + Motional Dephasing Error

- Item ID: `dephasing_error`
- Formula or requirement: `eps=tau/T2_spin+tau/T2_motional`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'dephasing_error'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `eps=tau/T2_spin+tau/T2_motional`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Spontaneous Raman Scattering Error (1Q)

- Item ID: `raman_scatter_1q`
- Formula or requirement: `eps_scat_1Q ~ pi*Gamma/Delta*branching`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'raman_scatter'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `eps_scat_1Q ~ pi*Gamma/Delta*branching`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Spontaneous Scattering Infidelity (2Q)

- Item ID: `scatter_infidelity_2q`
- Formula or requirement: `eps_scat_2Q=2*Gamma_scat*tau_MS`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'scatter_infidelity'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `eps_scat_2Q=2*Gamma_scat*tau_MS`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Total 2Q Infidelity Target

- Item ID: `total_two_qubit`
- Formula or requirement: `eps_total=sum channels <= 1e-3`
- Status: `PASS`
- calibration_infidelity: `6.168502750680848e-07`
- engineering_two_qubit_target_infidelity: `0.00035799999999996945`
- heating_infidelity: `3.36e-05`
- target_pass: `True`
- thermal_infidelity: `1.173508457818114e-05`
- total_model_infidelity: `4.595193485324922e-05`

### Virtual Z Frame Update

- Item ID: `virtual_z`
- Formula or requirement: `tau_VZ=0 ns, eps_VZ=0`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `tau_VZ=0 ns, eps_VZ=0`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

