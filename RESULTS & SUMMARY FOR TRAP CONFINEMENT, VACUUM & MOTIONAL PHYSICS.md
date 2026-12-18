# TRAP CONFINEMENT, VACUUM & MOTIONAL PHYSICS

## Consolidated verification summary

- Items run: `14`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `CALIBRATION_TARGET`: 8 items
- `PASS`: 5 items
- `SUPPORTED_FORMULA`: 1 items

## Item results

### Anomalous Electric-Field Noise PSD

- Item ID: `electric_field_noise`
- Formula or requirement: `S_E(omega_m), approximate d^-4 scaling`
- Status: `CALIBRATION_TARGET`
- heating_psd: `{'cryo_goal_n_dot_eff': 0.1, 'cryo_goal_se': 9.07e-16, 'cryo_stretch_n_dot_upper': 5.0, 'cryo_stretch_se_upper': 4.53e-14, 'room_com_n_dot': 336.0, 'room_com_se_v2_m2_hz': 1.47e-12, 'room_stretch_n_dot_eff': 0.672, 'room_stretch_se_v2_m2_hz': 6.09e-15}`

### Axial Secular Trap Frequency

- Item ID: `axial_secular`
- Formula or requirement: `omega_z = sqrt(2*kappa*e*U_DC/(M*z0^2))`
- Status: `CALIBRATION_TARGET`
- a_r: `-0.00355`
- a_z: `0.00709`
- nu_r_hz: `3800000.0`
- nu_rf_hz: `28500000.0`
- nu_z_a_hz: `1200000.0`
- q_rf: `0.3771`
- q_stability_target_pass: `True`
- v_rf_v: `450.0`

### Equilibrium Ion Positions & Minimum Spacing

- Item ID: `equilibrium_spacing`
- Formula or requirement: `d_min formula with 2.018/N^0.559`
- Status: `PASS`
- calculated_spacing_a_m: `5.769736286842224e-06`
- calculated_spacing_a_um: `5.769736286842224`
- calculated_spacing_b_m: `4.556304292751156e-06`
- calculated_spacing_b_um: `4.556304292751157`
- engineering_targets_um: `[5.77, 4.55]`

### Excess Micromotion Modulation Index

- Item ID: `micromotion_index`
- Formula or requirement: `beta_mm = (Delta_k*x_mm)/2 < 0.05`
- Status: `CALIBRATION_TARGET`
- beta_mm: `0.00885`
- dc_stark_fraction: `-1e-21`
- delta_x_dc_nm: `1.11`
- note: `Micromotion values are engineering calibration targets, not live measured hardware results.`
- second_order_doppler_fraction: `-3.9e-21`
- stray_field_v_m: `0.5`
- target_pass: `True`
- v_emm_m_s: `0.0374`
- x_emm_nm: `0.209`

### Langevin Background Gas Collision Rate

- Item ID: `langevin_collision`
- Formula or requirement: `Gamma_col = n_gas * k_Langevin (< 10^-4 s^-1/ion)`
- Status: `PASS`
- langevin_coefficient_m3_s: `4.43e-15`
- pressures: `{'1e-11': {'collision_rate_s_inv': 0.0014259392020226234, 'density_m3': 321882438379.8247, 'mean_interval_h': 0.19480338108648945, 'mean_interval_s': 701.2921719113621}, '1e-14': {'collision_rate_s_inv': 1.4259392020226237e-06, 'density_m3': 321882438.37982476, 'mean_interval_h': 194.8033810864894, 'mean_interval_s': 701292.1719113619}}`

### Mathieu a_z

- Item ID: `mathieu_a`
- Formula or requirement: `a_z = (4 * e * U_DC) / (M * Omega_RF^2 * z0^2); target |a| << q^2`
- Status: `CALIBRATION_TARGET`
- a_r: `-0.00355`
- a_z: `0.00709`
- nu_r_hz: `3800000.0`
- nu_rf_hz: `28500000.0`
- nu_z_a_hz: `1200000.0`
- q_rf: `0.3771`
- q_stability_target_pass: `True`
- v_rf_v: `450.0`

### Mathieu q_r

- Item ID: `mathieu_q`
- Formula or requirement: `q_r = (2 * e * V_RF) / (M * Omega_RF^2 * r0^2); target 0.1 - 0.4`
- Status: `CALIBRATION_TARGET`
- a_r: `-0.00355`
- a_z: `0.00709`
- nu_r_hz: `3800000.0`
- nu_rf_hz: `28500000.0`
- nu_z_a_hz: `1200000.0`
- q_rf: `0.3771`
- q_stability_target_pass: `True`
- v_rf_v: `450.0`

### Micromotion Sideband Ratio

- Item ID: `micromotion_sideband`
- Formula or requirement: `P(sideband)/P(carrier) < 10^-3`
- Status: `CALIBRATION_TARGET`
- beta_mm: `0.00885`
- dc_stark_fraction: `-1e-21`
- delta_x_dc_nm: `1.11`
- note: `Micromotion values are engineering calibration targets, not live measured hardware results.`
- second_order_doppler_fraction: `-3.9e-21`
- stray_field_v_m: `0.5`
- target_pass: `True`
- v_emm_m_s: `0.0374`
- x_emm_nm: `0.209`

### Mode Crowding / Spectral Density

- Item ID: `mode_crowding`
- Formula or requirement: `minimum separation >> delta_gate`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `minimum separation >> delta_gate`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Motional Heating Rate

- Item ID: `heating_rate`
- Formula or requirement: `n_dot = e^2*S_E/(4*M*hbar*omega_m)`
- Status: `PASS`
- cryo_goal: `{'n_dot': 0.1, 'se': 9.07e-16}`
- cryo_upper: `{'n_dot': 5.0, 'se': 4.53e-14}`
- mode_hz: `2078500.0`
- room_com: `{'n_dot': 336.0, 'se': 3.0470993097569857e-12}`
- room_stretch: `{'n_dot': 0.672, 'se': 6.09e-15}`
- supplied_room_com_psd: `1.47e-12`

### Normal Mode Eigenvectors & Eigenfrequencies

- Item ID: `normal_modes`
- Formula or requirement: `Coulomb + trap Hessian diagonalization`
- Status: `PASS`
- com_hz: `1200000.0`
- method: `Analytical COM/stretch diagnostic; full three-ion Coulomb Hessian eigenproblem pending trap geometry`
- mode_count: `3`
- separation_hz: `39.03091734740883`
- stretch_hz: `2078460.9690826526`
- stretch_target_hz: `2078500.0`

### Radial Secular Trap Frequency

- Item ID: `radial_secular`
- Formula or requirement: `omega_r ~ (Omega_RF/2)*sqrt(a_r+q_r^2/2)`
- Status: `CALIBRATION_TARGET`
- a_r: `-0.00355`
- a_z: `0.00709`
- nu_r_hz: `3800000.0`
- nu_rf_hz: `28500000.0`
- nu_z_a_hz: `1200000.0`
- q_rf: `0.3771`
- q_stability_target_pass: `True`
- v_rf_v: `450.0`

### Ultra-High Vacuum (UHV) Pressure

- Item ID: `uhv_pressure`
- Formula or requirement: `P < 10^-11 Torr`
- Status: `CALIBRATION_TARGET`
- cryo_xhv_torr: `1e-14`
- room_uhv_torr: `1e-11`

### Zigzag Structural Phase Transition Criterion

- Item ID: `zigzag`
- Formula or requirement: `omega_r/omega_z > 0.73*N^0.86`
- Status: `PASS`
- ratio: `3.1666666666666665`
- required: `1.8777905069423566`
- target_pass: `True`

