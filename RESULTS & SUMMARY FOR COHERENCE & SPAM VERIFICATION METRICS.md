# COHERENCE & SPAM VERIFICATION METRICS

## Consolidated verification summary

- Items run: `11`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `CALIBRATION_TARGET`: 4 items
- `PASS`: 1 items
- `PRE_FABRICATION_TARGET`: 5 items
- `SUPPORTED_FORMULA`: 1 items

## Item results

### Bright State Mean Count

- Item ID: `bright_count`
- Formula or requirement: `N1 >= 15-30 photons/shot`
- Status: `PRE_FABRICATION_TARGET`
- bright_mean_target: `93.5`
- conservative_count: `41.6`
- physical_hardware_measured: `0`
- target_pass: `True`
- window_ms: `1.0`

### Dark State Mean Count

- Item ID: `dark_count`
- Formula or requirement: `N0 < 0.5 photons/shot`
- Status: `PRE_FABRICATION_TARGET`
- dark_mean_range: `[0.021, 0.025]`
- physical_hardware_measured: `0`
- target_pass: `True`
- window_ms: `1.0`

### Energy Relaxation Time

- Item ID: `t1`
- Formula or requirement: `T1 > 10 s`
- Status: `CALIBRATION_TARGET`
- physical_hardware_measured: `0`
- t1_isomer_s: `1740.0`
- t1_spin_years: `7932.0`
- t2_optical_s: `100.0`
- t2_star_s: `10.0`
- t2_storage_s: `1000.0`

### Hahn-Echo / DD Coherence Time

- Item ID: `t2_echo`
- Formula or requirement: `T2 > 0.5-10 s`
- Status: `CALIBRATION_TARGET`
- physical_hardware_measured: `0`
- t1_isomer_s: `1740.0`
- t1_spin_years: `7932.0`
- t2_optical_s: `100.0`
- t2_star_s: `10.0`
- t2_storage_s: `1000.0`

### Mid-Circuit Measurement & Reset Crosstalk

- Item ID: `mc_mr_crosstalk`
- Formula or requirement: `eps_MCMR < 1e-3`
- Status: `PRE_FABRICATION_TARGET`
- physical_hardware_measured: `0`
- readout: `{'bright_conservative': 41.6, 'bright_mean': 93.5, 'collection_efficiency': 0.02293, 'dark_mean_high': 0.025, 'dark_mean_low': 0.021, 'f_practical_high': 0.9998, 'f_practical_low': 0.9995, 'f_theory': 0.99999, 'gamma_hz': 11435397.259066846, 'na': 0.55, 'saturation': 2.5, 'threshold': 5, 'window_ms': 1.0}`

### Motional Coherence Time

- Item ID: `motional_t2`
- Formula or requirement: `T2_motional >> tau_2Q`
- Status: `CALIBRATION_TARGET`
- physical_hardware_measured: `0`
- t1_isomer_s: `1740.0`
- t1_spin_years: `7932.0`
- t2_optical_s: `100.0`
- t2_star_s: `10.0`
- t2_storage_s: `1000.0`

### Off-Resonant Depumping / Shelving Leakage

- Item ID: `readout_leakage`
- Formula or requirement: `measured leakage rate during readout`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `measured leakage rate during readout`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Optical Pumping Fidelity

- Item ID: `pumping_fidelity`
- Formula or requirement: `P(|1> residual) < 5e-4`
- Status: `PRE_FABRICATION_TARGET`
- physical_hardware_measured: `0`
- readout: `{'bright_conservative': 41.6, 'bright_mean': 93.5, 'collection_efficiency': 0.02293, 'dark_mean_high': 0.025, 'dark_mean_low': 0.021, 'f_practical_high': 0.9998, 'f_practical_low': 0.9995, 'f_theory': 0.99999, 'gamma_hz': 11435397.259066846, 'na': 0.55, 'saturation': 2.5, 'threshold': 5, 'window_ms': 1.0}`

### Poisson / Decay Discriminator Threshold

- Item ID: `threshold_discriminator`
- Formula or requirement: `N_threshold minimizing equal error`
- Status: `PASS`
- false_bright: `9.207207924350097e-19`
- false_dark: `3.3121945479633094e-31`
- optimized_fidelity: `1.0`
- optimized_threshold: `8`
- practical_range: `[0.9995, 0.9998]`
- supplied_theory_fidelity: `0.99999`
- threshold: `5`

### Ramsey Dephasing Time

- Item ID: `t2_star`
- Formula or requirement: `T2* > 10-500 ms`
- Status: `CALIBRATION_TARGET`
- physical_hardware_measured: `0`
- t1_isomer_s: `1740.0`
- t1_spin_years: `7932.0`
- t2_optical_s: `100.0`
- t2_star_s: `10.0`
- t2_storage_s: `1000.0`

### Total SPAM Error

- Item ID: `spam_error`
- Formula or requirement: `eps_SPAM < 1e-3`
- Status: `PRE_FABRICATION_TARGET`
- physical_hardware_measured: `0`
- readout: `{'bright_conservative': 41.6, 'bright_mean': 93.5, 'collection_efficiency': 0.02293, 'dark_mean_high': 0.025, 'dark_mean_low': 0.021, 'f_practical_high': 0.9998, 'f_practical_low': 0.9995, 'f_theory': 0.99999, 'gamma_hz': 11435397.259066846, 'na': 0.55, 'saturation': 2.5, 'threshold': 5, 'window_ms': 1.0}`

