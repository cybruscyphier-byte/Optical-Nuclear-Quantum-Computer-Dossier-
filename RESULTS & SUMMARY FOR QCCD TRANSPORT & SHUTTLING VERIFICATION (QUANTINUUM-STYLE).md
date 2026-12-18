# QCCD TRANSPORT & SHUTTLING VERIFICATION (QUANTINUUM-STYLE)

## Consolidated verification summary

- Items run: `6`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `CALIBRATION_TARGET`: 3 items
- `PASS`: 1 items
- `SUPPORTED_FORMULA`: 2 items

## Item results

### Junction / Corner Crossing Heating & RF Barrier

- Item ID: `junction_crossing`
- Formula or requirement: `measured heating and pseudopotential barrier`
- Status: `CALIBRATION_TARGET`
- transport: `{'adiabaticity_parameter': 0.0053, 'dac_bits': '16-20', 'dac_rate_ms_s': '50-100', 'heating_phonons_per_hop': 0.05, 'peak_acceleration_m_s2': 2310000.0, 'peak_velocity_m_s': 18.75, 'shuttle_time_us': 25.0, 'swap_fidelity': 0.99995, 'voltage_sweep_v': '5-15', 'zone_hop_um': 250.0}`

### Linear Transport Speed vs. Adiabaticity

- Item ID: `transport_adiabaticity`
- Formula or requirement: `tau_transport >> 2*pi/omega_z`
- Status: `PASS`
- adiabaticity: `0.0053`
- heating_phonons_per_hop: `0.05`
- omega_z_rad_s: `7539822.368615503`
- peak_acceleration_m_s2: `2310000.0`
- peak_velocity_m_s: `18.75`
- swap_fidelity: `0.99995`
- target_pass: `True`
- tau_s: `2.4999999999999998e-05`
- zone_hop_um: `250.0`

### Mid-Circuit Sympathetic Recooling Time

- Item ID: `mid_circuit_recooling`
- Formula or requirement: `tau_recool`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `tau_recool`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Split / Merge Quartic Barrier Potential

- Item ID: `quartic_barrier`
- Formula or requirement: `V(x)=alpha*x^2+beta*x^4`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'quartic_potential'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `V(x)=alpha*x^2+beta*x^4`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Transport-Induced Motional Excitation

- Item ID: `transport_excitation`
- Formula or requirement: `Delta_nbar < 0.1 - 1.0 quanta`
- Status: `CALIBRATION_TARGET`
- transport: `{'adiabaticity_parameter': 0.0053, 'dac_bits': '16-20', 'dac_rate_ms_s': '50-100', 'heating_phonons_per_hop': 0.05, 'peak_acceleration_m_s2': 2310000.0, 'peak_velocity_m_s': 18.75, 'shuttle_time_us': 25.0, 'swap_fidelity': 0.99995, 'voltage_sweep_v': '5-15', 'zone_hop_um': 250.0}`

### Transport Phase Accumulation Tracking

- Item ID: `phase_tracking`
- Formula or requirement: `Delta_phi = integral(Delta_omega(x(t))*dt)`
- Status: `CALIBRATION_TARGET`
- transport: `{'adiabaticity_parameter': 0.0053, 'dac_bits': '16-20', 'dac_rate_ms_s': '50-100', 'heating_phonons_per_hop': 0.05, 'peak_acceleration_m_s2': 2310000.0, 'peak_velocity_m_s': 18.75, 'shuttle_time_us': 25.0, 'swap_fidelity': 0.99995, 'voltage_sweep_v': '5-15', 'zone_hop_um': 250.0}`

