# ATOMIC STRUCTURE & ISOTOPE SELECTION CRITERIA

## Consolidated verification summary

- Items run: `14`
- Physical measured hardware counts: `0`
- Scientific status: `PRE-FABRICATION DOSSIER`

## Status distribution

- `CALIBRATION_TARGET`: 1 items
- `CHECKLIST_VALUE`: 1 items
- `DATA_NOT_SUPPLIED`: 7 items
- `MODEL_STRUCTURE`: 2 items
- `SUPPLIED_REFERENCE`: 1 items
- `SUPPORTED_FORMULA`: 2 items

## Item results

### Branching Ratio to Metastable D-States

- Item ID: `metastable_branching_ratio`
- Formula or requirement: `Beta_D (repump requirement)`
- Status: `DATA_NOT_SUPPLIED`
- physical_hardware_measured: `0`
- required_evidence: `Independent atomic spectroscopy or sourced atomic-structure calculation`

### Differential Polarizability & BBR Shift

- Item ID: `bbr_shift`
- Formula or requirement: `Delta_nu_BBR`
- Status: `DATA_NOT_SUPPLIED`
- physical_hardware_measured: `0`
- required_evidence: `Independent atomic spectroscopy or sourced atomic-structure calculation`

### Dipole Transition Wavelengths

- Item ID: `dipole_transition_wavelengths`
- Formula or requirement: `UV (>= 313 nm) or Visible (400 - 700 nm)`
- Status: `CALIBRATION_TARGET`
- cooling_readout_repump_requirement: `UV >= 313 nm or visible 400-700 nm`
- supplied_vuv_wavelength_nm: `148.3821`
- wavelength_class: `Nuclear VUV wavelength; separate cooling/readout chemistry is required`

### Excited-State Fine-Structure Splitting

- Item ID: `fine_structure_splitting`
- Formula or requirement: `Delta_FS = E(P_3/2) - E(P_1/2)`
- Status: `DATA_NOT_SUPPLIED`
- physical_hardware_measured: `0`
- required_evidence: `Independent atomic spectroscopy or sourced atomic-structure calculation`

### First-Order Zeeman Sensitivity

- Item ID: `first_order_zeeman`
- Formula or requirement: `d(omega_0)/dB = 0 at B ~ 0`
- Status: `DATA_NOT_SUPPLIED`
- first_order_at_zero_field: `d omega/dB = 0 at B ~ 0`
- physical_hardware_measured: `0`
- quadratic_form: `Delta omega_Z2 = alpha_Z2 * B^2`
- required_evidence: `Measured or sourced alpha_Z2 and field calibration`

### Ground-State Hyperfine Splitting

- Item ID: `ground_hyperfine_splitting`
- Formula or requirement: `omega_0 / (2*pi) (typically 1 - 15 GHz)`
- Status: `DATA_NOT_SUPPLIED`
- formula: `omega_0/(2*pi)`
- required_evidence: `Measured or sourced ground-state hyperfine splitting`
- target_range_hz: `[1000000000.0, 15000000000.0]`

### Hyperfine / Optical Clock Transition

- Item ID: `hyperfine_clock_transition`
- Formula or requirement: `|F, m_F = 0> <-> |F', m_F = 0>`
- Status: `SUPPLIED_REFERENCE`
- frequency_hz: `2020407384335000.0`
- lifetime_s: `1740.0`
- wavelength_nm: `148.3821`

### Metastable D-State Lifetime

- Item ID: `metastable_lifetime`
- Formula or requirement: `tau_D >> tau_readout (e.g., > 1 s)`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `tau_D >> tau_readout (e.g., > 1 s)`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Natural Abundance / Isotope Enrichment Purity

- Item ID: `isotope_enrichment`
- Formula or requirement: `> 99% target isotope`
- Status: `DATA_NOT_SUPPLIED`
- physical_hardware_measured: `0`
- required_evidence: `Independent atomic spectroscopy or sourced atomic-structure calculation`

### Nuclear Spin (Data Qubit)

- Item ID: `nuclear_spin_data_qubit`
- Formula or requirement: `I = 1/2 (optimal) or I >= 3/2 with shelving`
- Status: `MODEL_STRUCTURE`
- manifold: `I=5/2 ground + I=3/2 excited`
- nuclear_spin: `2.5`
- qualification: `I=1/2 or I>=3/2 with shelving is preferred`
- selected_role: `Data qubit`

### Nuclear Spin (Sympathetic Cooling Ion)

- Item ID: `nuclear_spin_sympathetic_ion`
- Formula or requirement: `I = 0 (zero hyperfine splitting)`
- Status: `CHECKLIST_VALUE`
- hyperfine_splitting: `Not applicable in a zero-nuclear-spin ion`
- manifold: `I=0 sympathetic cooling ion`
- nuclear_spin: `0.0`
- selected_role: `Sympathetic cooling`

### Second-Order (Quadratic) Zeeman Shift

- Item ID: `quadratic_zeeman`
- Formula or requirement: `Delta_omega_Z2 = alpha_Z2 * B^2`
- Status: `DATA_NOT_SUPPLIED`
- first_order_at_zero_field: `d omega/dB = 0 at B ~ 0`
- physical_hardware_measured: `0`
- quadratic_form: `Delta omega_Z2 = alpha_Z2 * B^2`
- required_evidence: `Measured or sourced alpha_Z2 and field calibration`

### Spontaneous Emission Linewidth

- Item ID: `spontaneous_linewidth`
- Formula or requirement: `Gamma / (2*pi) (~ 10 - 25 MHz)`
- Status: `SUPPORTED_FORMULA`
- defaults: `{}`
- explanation: `The formula and its output interface are retained for independent replay.`
- formula: `Gamma / (2*pi) (~ 10 - 25 MHz)`
- required_input: `Measured apparatus data or an externally sourced dataset if hardware validation is intended.`

### Valence Electron Configuration

- Item ID: `valence_electron_configuration`
- Formula or requirement: `Singly ionized alkali-earth-like (^2S_1/2 ground manifold)`
- Status: `MODEL_STRUCTURE`
- current_model_scope: `229Th3+ valence state is not represented by a fully measured electronic-structure calculation`
- electron_configuration: `^2S_1/2 ground manifold`
- ion_class: `Singly ionized alkali-earth-like`

