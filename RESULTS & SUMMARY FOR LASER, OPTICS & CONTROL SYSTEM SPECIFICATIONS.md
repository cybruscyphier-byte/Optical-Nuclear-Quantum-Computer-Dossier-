# LASER, OPTICS & CONTROL SYSTEM SPECIFICATIONS

## Consolidated verification summary

- Items run: `10`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `CALIBRATION_TARGET`: 3 items
- `FORMULA_CHECK`: 1 items
- `PASS`: 2 items
- `SUPPORTED_FORMULA`: 4 items

## Item results

### Ambient Magnetic Field Stability / Shielding

- Item ID: `magnetic_stability`
- Formula or requirement: `Delta_B < 10-100 uG`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `Delta_B < 10-100 uG`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Differential AC Stark Shift Compensation

- Item ID: `ac_stark`
- Formula or requirement: `delta_AC=(Omega1^2-Omega2^2)/(4*Delta_opt)=0`
- Status: `SUPPORTED_FORMULA`
- defaults: `{'type': 'ac_stark'}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `delta_AC=(Omega1^2-Omega2^2)/(4*Delta_opt)=0`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Laser Intensity Noise PSD / RIN

- Item ID: `laser_rin`
- Formula or requirement: `Delta_Omega/Omega < 1e-3`
- Status: `CALIBRATION_TARGET`
- laser: `{'bb1_tolerance': 0.012, 'diode_linewidth_hz': 100000.0, 'diode_rin_dbc_hz': -130.0, 'rin_dbc_hz': -120.0, 'rms_jitter_fraction': 0.001, 'vuv_linewidth_hz_cryo': 10.0, 'vuv_linewidth_hz_room': 1.0, 'vuv_wavelength_nm': 148.3821}`

### Laser Phase / Frequency Noise & Linewidth

- Item ID: `laser_phase_linewidth`
- Formula or requirement: `Delta_nu << 1/tau_gate`
- Status: `CALIBRATION_TARGET`
- laser: `{'bb1_tolerance': 0.012, 'diode_linewidth_hz': 100000.0, 'diode_rin_dbc_hz': -130.0, 'rin_dbc_hz': -120.0, 'rms_jitter_fraction': 0.001, 'vuv_linewidth_hz_cryo': 10.0, 'vuv_linewidth_hz_room': 1.0, 'vuv_wavelength_nm': 148.3821}`

### LO / RF Synthesizer Phase Resolution

- Item ID: `phase_resolution`
- Formula or requirement: `Delta_phi < 1e-4 rad`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `Delta_phi < 1e-4 rad`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Neighbor Optical Amplitude Crosstalk

- Item ID: `neighbor_crosstalk`
- Formula or requirement: `Omega_neighbor/Omega_target < 1e-2`
- Status: `PASS`
- neighbor_db_a: `-128.5`
- neighbor_db_b: `-79.92`
- neighbor_error_b: `2.4e-08`
- spacing_a_um: `5.77`
- spacing_b_um: `4.55`
- waist_um: `1.5`
- zone_db: `-150.0`

### Optical Beam Waist vs. Ion Spacing

- Item ID: `waist_spacing`
- Formula or requirement: `w0 < d_min/2`
- Status: `PASS`
- neighbor_db_a: `-128.5`
- neighbor_db_b: `-79.92`
- neighbor_error_b: `2.4e-08`
- spacing_a_um: `5.77`
- spacing_b_um: `4.55`
- waist_um: `1.5`
- zone_db: `-150.0`

### Optical Detuning for Raman Gates

- Item ID: `optical_detuning`
- Formula or requirement: `Delta_opt >> Gamma, omega0`
- Status: `CALIBRATION_TARGET`
- laser: `{'bb1_tolerance': 0.012, 'diode_linewidth_hz': 100000.0, 'diode_rin_dbc_hz': -130.0, 'rin_dbc_hz': -120.0, 'rms_jitter_fraction': 0.001, 'vuv_linewidth_hz_cryo': 10.0, 'vuv_linewidth_hz_room': 1.0, 'vuv_wavelength_nm': 148.3821}`

### RF Trap Voltage Amplitude Stability

- Item ID: `rf_voltage_stability`
- Formula or requirement: `Delta_V/V < 10 ppm`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `Delta_V/V < 10 ppm`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Two-Photon Raman Rabi Frequency

- Item ID: `raman_rabi`
- Formula or requirement: `Omega_1Q=Omega1*Omega2/(2*Delta_opt)`
- Status: `FORMULA_CHECK`
- detuning_rad_s: `628318530.7179586`
- note: `Illustrative 1 MHz beams and 100 MHz detuning demonstrate the supplied Raman relation.`
- omega1_rad_s: `6283185.307179586`
- omega1q_hz: `5000.0`
- omega1q_rad_s: `31415.926535897932`
- omega2_rad_s: `6283185.307179586`

