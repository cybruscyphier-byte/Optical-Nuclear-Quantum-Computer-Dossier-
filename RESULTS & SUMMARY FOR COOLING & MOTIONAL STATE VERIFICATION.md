# COOLING & MOTIONAL STATE VERIFICATION

## Consolidated verification summary

- Items run: `8`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `ILLUSTRATIVE_CALCULATION`: 2 items
- `ILLUSTRATIVE_TARGET`: 1 items
- `PASS`: 3 items
- `SUPPORTED_FORMULA`: 2 items

## Item results

### Doppler Cooling Temperature Limit

- Item ID: `doppler_temperature`
- Formula or requirement: `T_D = hbar*Gamma/(2*k_B)`
- Status: `ILLUSTRATIVE_CALCULATION`
- doppler_nbar: `0.7583333333333332`
- doppler_temperature_k: `4.367311194087325e-05`
- gamma_hz: `11435397.259066846`
- mode_hz: `1200000.0`
- warning: `Readout Gamma is not necessarily the exact Doppler-cooling linewidth.`

### Doppler Mean Phonon Number

- Item ID: `doppler_phonon`
- Formula or requirement: `n_bar_D = k_B*T_D/(hbar*omega_m)`
- Status: `ILLUSTRATIVE_CALCULATION`
- doppler_nbar: `0.7583333333333332`
- doppler_temperature_k: `4.367311194087325e-05`
- gamma_hz: `11435397.259066846`
- mode_hz: `1200000.0`
- warning: `Readout Gamma is not necessarily the exact Doppler-cooling linewidth.`

### Ground-State Cooling Target

- Item ID: `ground_cooling`
- Formula or requirement: `nbar < 0.05`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `nbar < 0.05`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Lamb-Dicke Parameter (N-Ion Mode m)

- Item ID: `lamb_dicke_mode`
- Formula or requirement: `eta_i,m = b_i,m*eta_1`
- Status: `PASS`
- delta_k_m_inv: `42344631.240423106`
- eta_com: `0.18158023849294752`
- eta_stretch: `0.10483539957341971`
- lamb_dicke_dimensionless: `0.012089507104090427`
- nbar_target: `0.05`
- target_pass: `True`

### Lamb-Dicke Parameter (Single Ion)

- Item ID: `lamb_dicke_single`
- Formula or requirement: `eta_1 = Delta_k*sqrt(hbar/(2*M*omega_m))`
- Status: `PASS`
- delta_k_m_inv: `42344631.240423106`
- eta_com: `0.18158023849294752`
- eta_stretch: `0.10483539957341971`
- lamb_dicke_dimensionless: `0.012089507104090427`
- nbar_target: `0.05`
- target_pass: `True`

### Lamb-Dicke Regime Criterion

- Item ID: `lamb_dicke_regime`
- Formula or requirement: `eta^2*(2*nbar+1) << 1`
- Status: `PASS`
- delta_k_m_inv: `42344631.240423106`
- eta_com: `0.18158023849294752`
- eta_stretch: `0.10483539957341971`
- lamb_dicke_dimensionless: `0.012089507104090427`
- nbar_target: `0.05`
- target_pass: `True`

### Sideband Asymmetry Thermometry

- Item ID: `sideband_asymmetry`
- Formula or requirement: `nbar = R/(1-R), R=IRSB/IBSB`
- Status: `ILLUSTRATIVE_TARGET`
- derived_nbar: `0.049999947500002626`
- example_rsb_bsb_ratio: `0.047619`
- note: `No measured RSB/BSB hardware histogram supplied; the example uses the 0.05-phonon target.`
- target_nbar: `0.05`

### Sympathetic Cooling Efficiency

- Item ID: `sympathetic_cooling`
- Formula or requirement: `mass ratio 0.5-2.0 and participation > 0.1`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `mass ratio 0.5-2.0 and participation > 0.1`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

