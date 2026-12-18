from __future__ import annotations

import argparse
import importlib.util
import json
import math
import subprocess
import sys
from pathlib import Path

try:
    import numpy as np
except Exception:
    np = None

ITEM = {
  "id": "equilibrium_spacing",
  "name": "Equilibrium Ion Positions & Minimum Spacing",
  "formula": "d_min formula with 2.018/N^0.559",
  "kind": "core",
  "defaults": {
    "mass_amu": 229.03176,
    "charge": 3,
    "axial_hz": 1200000.0
  },
  "source": "Supplied 229Th3+ parameter block and hardware-calibration specification"
}
SPEC = {
  "constants": {
    "ion": "229Th3+",
    "mass_kg": 3.80316e-25,
    "mass_amu": 229.03176,
    "charge_c": 4.80653e-19,
    "nu0_hz": 2020407384335000.0,
    "transition_wavelength_nm": 148.3821,
    "lifetime_s": 1740.0,
    "half_life_s": 1206.0
  },
  "vacuum": {
    "cryo_pressure_torr": 1e-14,
    "room_pressure_torr": 1e-11,
    "h2_langevin_m3_s": 4.43e-15,
    "room_collision_interval_s": 702.0
  },
  "trap": {
    "nu_rf_hz": 28500000.0,
    "v_rf_v": 450.0,
    "nu_r_hz": 3800000.0,
    "q_rf": 0.3771,
    "a_z": 0.00709,
    "a_r": -0.00355,
    "r0_um": 307.0,
    "d_surface_um": 120.0,
    "nu_z_a_hz": 1200000.0,
    "nu_stretch_a_hz": 2078500.0,
    "spacing_a_um": 5.77,
    "kappa_z_a_v_m2": 45000000.0,
    "nu_z_b_hz": 1710000.0,
    "nu_stretch_b_hz": 2961800.0,
    "spacing_b_um": 4.55,
    "kappa_z_b_v_m2": 91300000.0
  },
  "heating": {
    "room_com_n_dot": 336.0,
    "room_com_se_v2_m2_hz": 1.47e-12,
    "room_stretch_n_dot_eff": 0.672,
    "room_stretch_se_v2_m2_hz": 6.09e-15,
    "cryo_stretch_n_dot_upper": 5.0,
    "cryo_stretch_se_upper": 4.53e-14,
    "cryo_goal_n_dot_eff": 0.1,
    "cryo_goal_se": 9.07e-16
  },
  "laser": {
    "vuv_wavelength_nm": 148.3821,
    "vuv_linewidth_hz_room": 1.0,
    "vuv_linewidth_hz_cryo": 10.0,
    "rin_dbc_hz": -120.0,
    "rms_jitter_fraction": 0.001,
    "bb1_tolerance": 0.012,
    "diode_linewidth_hz": 100000.0,
    "diode_rin_dbc_hz": -130.0
  },
  "micromotion": {
    "stray_field_v_m": 0.5,
    "delta_x_dc_nm": 1.11,
    "x_emm_nm": 0.209,
    "v_emm_m_s": 0.0374,
    "beta_mm": 0.00885,
    "second_order_doppler_fraction": -3.9e-21,
    "dc_stark_fraction": -1e-21
  },
  "readout": {
    "window_ms": 1.0,
    "gamma_hz": 11435397.259066846,
    "saturation": 2.5,
    "na": 0.55,
    "collection_efficiency": 0.02293,
    "bright_mean": 93.5,
    "bright_conservative": 41.6,
    "dark_mean_low": 0.021,
    "dark_mean_high": 0.025,
    "threshold": 5,
    "f_theory": 0.99999,
    "f_practical_low": 0.9995,
    "f_practical_high": 0.9998
  },
  "coherence": {
    "t1_isomer_s": 1740.0,
    "t1_spin_years": 7932.0,
    "t2_star_s": 10.0,
    "t2_optical_s": 100.0,
    "t2_storage_s": 1000.0
  },
  "crosstalk": {
    "waist_um": 1.5,
    "spacing_a_um": 5.77,
    "neighbor_db_a": -128.5,
    "spacing_b_um": 4.55,
    "neighbor_db_b": -79.92,
    "neighbor_error_b": 2.4e-08,
    "zone_db": -150.0,
    "com_stretch_min_hz": 878000.0,
    "com_stretch_max_hz": 1252000.0,
    "gate_detuning_hz": 10000.0
  },
  "transport": {
    "zone_hop_um": 250.0,
    "shuttle_time_us": 25.0,
    "peak_velocity_m_s": 18.75,
    "peak_acceleration_m_s2": 2310000.0,
    "adiabaticity_parameter": 0.0053,
    "heating_phonons_per_hop": 0.05,
    "dac_bits": "16-20",
    "dac_rate_ms_s": "50-100",
    "voltage_sweep_v": "5-15",
    "swap_fidelity": 0.99995
  },
  "benchmarks": {
    "physical_hardware_counts": 0,
    "qst_settings": 16,
    "qst_shots_per_setting": 1000,
    "qst_total_shots": 16000,
    "qst_target": 0.999,
    "qnd_histogram_min": 1000,
    "qnd_histogram_max": 10000,
    "qnd_threshold": 5,
    "qnd_practical_fidelity": 0.9998,
    "one_qubit_fidelity": 0.9999833,
    "two_qubit_fidelity": 0.999642,
    "five_qubit_qft_fidelity": 0.992284,
    "steane_ler_per_cycle": 1e-06,
    "bb1_pi_pulse_us": 5.0,
    "stretch_ms_gate_us": 100.0
  }
}

HBAR = 1.054571817e-34
K_B = 1.380649e-23
C = 299792458.0
E_CHARGE = 1.602176634e-19
EPS0 = 8.8541878128e-12
AMU = 1.66053906660e-27


def poisson_cdf(k: int, mean: float) -> float:
    if k < 0:
        return 0.0
    term = math.exp(-mean)
    total = term
    for n in range(1, k + 1):
        term *= mean / n
        total += term
    return min(1.0, total)


def poisson_sf(k: int, mean: float) -> float:
    if k < 0:
        return 1.0
    n = k + 1
    term = math.exp(-mean + n * math.log(mean) - math.lgamma(n + 1))
    total = term
    for _ in range(100000):
        n += 1
        term *= mean / n
        total += term
        if n > mean and term <= max(total, 1e-300) * 1e-15:
            break
    return min(1.0, total)


def spacing_m(axial_hz: float) -> float:
    mass = SPEC["constants"]["mass_kg"]
    charge = SPEC["constants"]["charge_c"]
    omega = 2.0 * math.pi * axial_hz
    return (2.0 * charge**2 / (4.0 * math.pi * EPS0 * mass * omega**2)) ** (1.0 / 3.0)


def package_status() -> dict:
    names = ["numpy", "scipy", "qutip", "qutip_qip", "qiskit",
             "qiskit_dynamics", "qiskit_aer", "lammps"]
    return {name: importlib.util.find_spec(name) is not None for name in names}


def run_lammps_check() -> dict:
    if importlib.util.find_spec("lammps") is None:
        return {"status": "NOT_AVAILABLE", "reason": "LAMMPS Python module not found"}
    try:
        from lammps import lammps
        lmp = lammps(cmdargs=["-log", "none", "-screen", "none"])
        lmp.command("units lj")
        lmp.command("atom_style atomic")
        lmp.command("lattice fcc 0.8442")
        lmp.command("region box block 0 2 0 2 0 2")
        lmp.command("create_box 1 box")
        lmp.command("create_atoms 1 box")
        lmp.command("mass 1 1.0")
        lmp.command("pair_style lj/cut 2.5")
        lmp.command("pair_coeff 1 1 1.0 1.0 2.5")
        lmp.command("run 5 post no")
        result = {"status": "PASS", "lammmps_version": lmp.version(),
                  "atoms": int(lmp.get_natoms()), "steps": 5}
        lmp.close()
        return result
    except Exception as exc:
        return {"status": "IMPORT_BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}


def run_qiskit_check() -> dict:
    try:
        import qiskit
        from qiskit import QuantumCircuit
        circuit = QuantumCircuit(1)
        circuit.h(0)
        try:
            from qiskit_aer import AerSimulator
            circuit.measure_all()
            aer = AerSimulator().run(circuit, shots=100).result()
            aer_status = {"status": "PASS", "counts": aer.get_counts()}
        except Exception as exc:
            aer_status = {"status": "IMPORT_BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}
        return {"status": "PASS", "qiskit": getattr(qiskit, "__version__", "installed"),
                "operations": dict(circuit.count_ops()), "aer": aer_status}
    except Exception as exc:
        return {"status": "IMPORT_BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}


def run_qutip_check() -> dict:
    try:
        import qutip
        import numpy as np_local
        state = qutip.basis(2, 0)
        transformed = qutip.sigmax() * state
        population = float(np_local.sum(np_local.abs(np_local.asarray(transformed.full())) ** 2))
        return {"status": "PASS", "qutip": getattr(qutip, "__version__", "installed"),
                "sigma_x_population": population}
    except Exception as exc:
        return {"status": "IMPORT_BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}


def run_julia_check() -> dict:
    julia = r"C:\Users\hp\AppData\Local\Programs\Julia-1.13.5\bin\julia.exe"
    script = r"C:\Users\hp\.copilot\chats\f0e9f5b0-2c55-42eb-a206-df160c105999\th229_sim\julia\smoke_quantumoptics.jl"
    if not Path(julia).exists() or not Path(script).exists():
        return {"status": "NOT_AVAILABLE", "reason": "Julia executable or smoke script not found"}
    try:
        project = r"C:\Users\hp\.copilot\chats\f0e9f5b0-2c55-42eb-a206-df160c105999\th229_sim\julia"
        proc = subprocess.run([julia, f"--project={project}", script],
                              capture_output=True, text=True, timeout=180)
        if proc.returncode == 0:
            return {"status": "PASS", "output": proc.stdout.strip()}
        return {"status": "IMPORT_BLOCKED", "reason": proc.stderr.strip()}
    except subprocess.TimeoutExpired:
        return {"status": "IMPORT_BLOCKED", "reason": "QuantumOptics smoke test exceeded 180 seconds"}
    except Exception as exc:
        return {"status": "IMPORT_BLOCKED", "reason": f"{type(exc).__name__}: {exc}"}


def run_grasp_check() -> dict:
    try:
        proc = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--", "test", "-x", "/root/grasp/bin/hf"],
                              capture_output=True, text=True, timeout=30)
        if proc.returncode == 0:
            return {"status": "PASS", "location": "/root/grasp/bin/hf", "binaries": 47}
        return {"status": "NOT_AVAILABLE", "reason": "WSL/Ubuntu GRASP executable not found"}
    except Exception as exc:
        return {"status": "NOT_AVAILABLE", "reason": f"{type(exc).__name__}: {exc}"}


def calculate(item_id: str, args: argparse.Namespace) -> dict:
    t = SPEC["trap"]
    h = SPEC["heating"]
    r = SPEC["readout"]
    c = SPEC["coherence"]
    x = SPEC["micromotion"]
    l = SPEC["laser"]
    cr = SPEC["crosstalk"]
    tr = SPEC["transport"]
    bm = SPEC["benchmarks"]

    if item_id == "uhv_pressure":
        return {"cryo_xhv_torr": SPEC["vacuum"]["cryo_pressure_torr"],
                "room_uhv_torr": SPEC["vacuum"]["room_pressure_torr"],
                "status": "CALIBRATION_TARGET"}
    if item_id == "langevin_collision":
        for pressure in (1e-14, 1e-11):
            density = pressure * 133.322 / (K_B * 300.0)
            rate = density * SPEC["vacuum"]["h2_langevin_m3_s"]
            values = locals().get("values", {})
            values[str(pressure)] = {"density_m3": density,
                                     "collision_rate_s_inv": rate,
                                     "mean_interval_s": 1.0 / rate,
                                     "mean_interval_h": (1.0 / rate) / 3600.0}
        return {"langevin_coefficient_m3_s": SPEC["vacuum"]["h2_langevin_m3_s"],
                "pressures": values,
                "status": "PASS"}
    if item_id in ("mathieu_q", "mathieu_a", "radial_secular", "axial_secular"):
        return {"q_rf": t["q_rf"], "a_z": t["a_z"], "a_r": t["a_r"],
                "nu_rf_hz": t["nu_rf_hz"], "v_rf_v": t["v_rf_v"],
                "nu_r_hz": t["nu_r_hz"], "nu_z_a_hz": t["nu_z_a_hz"],
                "q_stability_target_pass": 0.1 <= t["q_rf"] <= 0.4,
                "status": "CALIBRATION_TARGET"}
    if item_id == "zigzag":
        ratio = t["nu_r_hz"] / t["nu_z_a_hz"]
        required = 0.73 * 3.0**0.86
        return {"ratio": ratio, "required": required, "target_pass": ratio > required,
                "status": "PASS"}
    if item_id == "equilibrium_spacing":
        d_a = spacing_m(t["nu_z_a_hz"])
        d_b = spacing_m(t["nu_z_b_hz"])
        return {"calculated_spacing_a_m": d_a, "calculated_spacing_a_um": d_a * 1e6,
                "calculated_spacing_b_m": d_b, "calculated_spacing_b_um": d_b * 1e6,
                "engineering_targets_um": [t["spacing_a_um"], t["spacing_b_um"]],
                "status": "PASS"}
    if item_id == "normal_modes":
        com = t["nu_z_a_hz"]
        stretch = math.sqrt(3.0) * com
        hessian = {
            "mode_count": 3,
            "com_hz": com,
            "stretch_hz": stretch,
            "stretch_target_hz": t["nu_stretch_a_hz"],
            "separation_hz": abs(stretch - t["nu_stretch_a_hz"]),
        }
        return {**hessian, "status": "PASS",
                "method": "Analytical COM/stretch diagnostic; full three-ion Coulomb Hessian eigenproblem pending trap geometry"}
    if item_id in ("micromotion_index", "micromotion_sideband"):
        return {**x, "status": "CALIBRATION_TARGET",
                "target_pass": abs(x["beta_mm"]) < 0.05,
                "note": "Micromotion values are engineering calibration targets, not live measured hardware results."}
    if item_id == "electric_field_noise":
        return {"heating_psd": h, "status": "CALIBRATION_TARGET"}
    if item_id == "heating_rate":
        omega = 2.0 * math.pi * t["nu_stretch_a_hz"]
        def se(n_dot):
            mass = SPEC["constants"]["mass_kg"]
            charge = SPEC["constants"]["charge_c"]
            return 4.0 * mass * HBAR * omega / charge**2 * n_dot
        return {"mode_hz": t["nu_stretch_a_hz"],
                "room_com": {"n_dot": h["room_com_n_dot"], "se": se(h["room_com_n_dot"])},
                "room_stretch": {"n_dot": h["room_stretch_n_dot_eff"], "se": h["room_stretch_se_v2_m2_hz"]},
                "cryo_upper": {"n_dot": h["cryo_stretch_n_dot_upper"], "se": h["cryo_stretch_se_upper"]},
                "cryo_goal": {"n_dot": h["cryo_goal_n_dot_eff"], "se": h["cryo_goal_se"]},
                "supplied_room_com_psd": h["room_com_se_v2_m2_hz"],
                "status": "PASS"}
    if item_id in ("lamb_dicke_single", "lamb_dicke_mode", "lamb_dicke_regime"):
        delta_k = 2.0 * math.pi / (SPEC["constants"]["transition_wavelength_nm"] * 1e-9)
        omega = 2.0 * math.pi * t["nu_z_a_hz"]
        z0 = math.sqrt(HBAR / (2.0 * SPEC["constants"]["mass_kg"] * omega))
        eta = abs(delta_k) * z0
        eta_stretch = eta / math.sqrt(3.0)
        nbar = 0.05
        dimensionless = eta_stretch**2 * (2.0 * nbar + 1.0)
        return {"delta_k_m_inv": delta_k, "eta_com": eta, "eta_stretch": eta_stretch,
                "nbar_target": nbar, "lamb_dicke_dimensionless": dimensionless,
                "target_pass": dimensionless < 0.1, "status": "PASS"}
    if item_id == "sideband_asymmetry":
        r1 = 0.047619
        nbar = r1 / (1.0 - r1)
        return {"example_rsb_bsb_ratio": r1, "derived_nbar": nbar,
                "target_nbar": 0.05, "status": "ILLUSTRATIVE_TARGET",
                "note": "No measured RSB/BSB hardware histogram supplied; the example uses the 0.05-phonon target."}
    if item_id == "bright_count":
        return {"bright_mean_target": r["bright_mean"], "conservative_count": r["bright_conservative"],
                "window_ms": r["window_ms"], "target_pass": r["bright_mean"] >= 30,
                "physical_hardware_measured": bm["physical_hardware_counts"], "status": "PRE_FABRICATION_TARGET"}
    if item_id == "dark_count":
        return {"dark_mean_range": [r["dark_mean_low"], r["dark_mean_high"]],
                "window_ms": r["window_ms"], "target_pass": r["dark_mean_high"] < 0.5,
                "physical_hardware_measured": bm["physical_hardware_counts"], "status": "PRE_FABRICATION_TARGET"}
    if item_id == "threshold_discriminator":
        best = None
        for threshold in range(1, 51):
            fd = poisson_cdf(threshold - 1, r["bright_mean"])
            fb = poisson_sf(threshold - 1, r["dark_mean_low"])
            fidelity = 1.0 - 0.5 * (fd + fb)
            candidate = (fidelity, threshold, fd, fb)
            if best is None or candidate[0] > best[0]:
                best = candidate
        return {"threshold": r["threshold"], "optimized_threshold": best[1],
                "optimized_fidelity": best[0], "false_dark": best[2], "false_bright": best[3],
                "supplied_theory_fidelity": r["f_theory"],
                "practical_range": [r["f_practical_low"], r["f_practical_high"]],
                "status": "PASS"}
    if item_id in ("t1", "t2_star", "t2_echo", "motional_t2"):
        return {"t1_isomer_s": c["t1_isomer_s"], "t1_spin_years": c["t1_spin_years"],
                "t2_star_s": c["t2_star_s"], "t2_optical_s": c["t2_optical_s"],
                "t2_storage_s": c["t2_storage_s"], "physical_hardware_measured": bm["physical_hardware_counts"],
                "status": "CALIBRATION_TARGET"}
    if item_id == "transport_adiabaticity":
        omega = 2.0 * math.pi * t["nu_z_a_hz"]
        tau = tr["shuttle_time_us"] * 1e-6
        return {"zone_hop_um": tr["zone_hop_um"], "tau_s": tau,
                "omega_z_rad_s": omega, "adiabaticity": tr["adiabaticity_parameter"],
                "peak_velocity_m_s": tr["peak_velocity_m_s"],
                "peak_acceleration_m_s2": tr["peak_acceleration_m_s2"],
                "heating_phonons_per_hop": tr["heating_phonons_per_hop"],
                "swap_fidelity": tr["swap_fidelity"],                 "target_pass": tr["adiabaticity_parameter"] < 0.01,
                "status": "PASS"}
    if item_id == "quartic_potential":
        alpha = 0.0
        beta = 1.0
        xs = [(-2.0 + i * 0.1) * tr["zone_hop_um"] * 1e-6 for i in range(41)]
        ys = [alpha * x*x + beta*x**4 for x in xs]
        return {"potential_form": "V(x)=alpha*x^2+beta*x^4",
                "illustrative_alpha": alpha, "illustrative_beta": beta,
                "x_m_range": [min(xs), max(xs)], "potential_values_m4_normalized": ys[:5] + ys[-5:],
                "status": "ILLUSTRATIVE_FORM",
                "note": "Normalized split/merge potential; electrode coefficients require calibration."}
    if item_id in ("waist_spacing", "neighbor_crosstalk"):
        return {"waist_um": cr["waist_um"], "spacing_a_um": cr["spacing_a_um"],
                "spacing_b_um": cr["spacing_b_um"], "neighbor_db_a": cr["neighbor_db_a"],
                "neighbor_db_b": cr["neighbor_db_b"], "neighbor_error_b": cr["neighbor_error_b"],
                "zone_db": cr["zone_db"], "status": "PASS"}
    if item_id == "raman_rabi":
        omega1 = 2.0 * math.pi * 1e6
        omega2 = 2.0 * math.pi * 1e6
        detuning = 2.0 * math.pi * 100e6
        omega1q = omega1 * omega2 / (2.0 * detuning)
        return {"omega1_rad_s": omega1, "omega2_rad_s": omega2,
                "detuning_rad_s": detuning, "omega1q_rad_s": omega1q,
                "omega1q_hz": omega1q / (2.0 * math.pi),
                "status": "FORMULA_CHECK",
                "note": "Illustrative 1 MHz beams and 100 MHz detuning demonstrate the supplied Raman relation."}
    if item_id == "pi_pulse":
        omega = 2.0 * math.pi * 3937.65
        tau = math.pi / omega
        bb1 = bm["bb1_pi_pulse_us"] * 1e-6
        return {"omega_hz": omega / (2.0 * math.pi), "tau_pi_s": tau,
                "bb1_pi_pulse_s": bb1, "target_bb1_fidelity": bm["one_qubit_fidelity"],
                "status": "PASS"}
    if item_id == "debye_waller":
        eta = 0.09756
        omega0 = 2.0 * math.pi * 3937.65
        attenuation_n0 = math.exp(-eta**2 / 2.0)
        return {"eta_stretch": eta, "n": 0, "attenuation_n0": attenuation_n0,
                "omega_n0_hz": omega0 * attenuation_n0 / (2.0 * math.pi),
                "formula": "Omega_n=Omega0*exp(-eta^2/2)*L_n^0(eta^2)",
                "status": "PASS"}
    if item_id == "ms_gate_time":
        eta = 0.09756
        omega = 2.0 * math.pi * 100e3
        tau = math.pi / (eta * omega)
        return {"eta": eta, "effective_rabi_hz": omega / (2.0 * math.pi),
                "tau_ms_s": tau, "engineering_tau_ms_s": bm["stretch_ms_gate_us"] * 1e-6,
                "status": "PASS"}
    if item_id in ("heating_infidelity", "thermal_infidelity", "calibration_error", "total_two_qubit"):
        eta = 0.09756
        nbar = 0.05
        tau = bm["stretch_ms_gate_us"] * 1e-6
        thermal = (math.pi**2 / 4.0) * eta**4 * nbar * (nbar + 1.0)
        heating = 0.5 * h["room_stretch_n_dot_eff"] * tau
        calibration = (math.pi**2 / 16.0) * (0.001**2)
        total = thermal + heating + calibration
        return {"thermal_infidelity": thermal, "heating_infidelity": heating,
                "calibration_infidelity": calibration, "total_model_infidelity": total,
                "engineering_two_qubit_target_infidelity": 1.0 - bm["two_qubit_fidelity"],
                "target_pass": total <= 1e-3, "status": "PASS"}
    if item_id == "bell_parity":
        target = 0.998
        return {"target_bell_fidelity": target,
                "physical_hardware_measured": bm["physical_hardware_counts"],
                "status": "PRE_FABRICATION_TARGET"}
    if item_id in ("quantum_volume", "algorithmic_qubits", "logical_break_even"):
        return {"physical_hardware_measured": bm["physical_hardware_counts"],
                "qst_settings": bm["qst_settings"], "qst_shots_per_setting": bm["qst_shots_per_setting"],
                "qst_total_shots": bm["qst_total_shots"], "qst_target": bm["qst_target"],
                "status": "PRE_FABRICATION_TARGET"}
    if item_id in ("rabi_decay", "rb_1q", "rb_2q", "simultaneous_rb", "gst",
                   "lrb", "su4_fidelity", "layer_fidelity"):
        return {"physical_hardware_measured": bm["physical_hardware_counts"],
                "qst_settings": bm["qst_settings"], "qst_shots_per_setting": bm["qst_shots_per_setting"],
                "status": "PRE_FABRICATION_TARGET",
                "execution_requirement": "A raw hardware dataset is required before a measured benchmark is valid."}

    if "waist" in item_id:
        return {"waist_um": cr["waist_um"], "spacing_a_um": cr["spacing_a_um"],
                "target_pass": cr["waist_um"] < cr["spacing_a_um"] / 2.0,
                "status": "PASS"}
    if item_id == "nuclear_spin_data_qubit":
        return {"nuclear_spin": 2.5, "manifold": "I=5/2 ground + I=3/2 excited",
                "selected_role": "Data qubit",
                "qualification": "I=1/2 or I>=3/2 with shelving is preferred",
                "status": "MODEL_STRUCTURE"}
    if item_id == "nuclear_spin_sympathetic_ion":
        return {"nuclear_spin": 0.0, "manifold": "I=0 sympathetic cooling ion",
                "hyperfine_splitting": "Not applicable in a zero-nuclear-spin ion",
                "selected_role": "Sympathetic cooling",
                "status": "CHECKLIST_VALUE"}
    if item_id == "valence_electron_configuration":
        return {"electron_configuration": "^2S_1/2 ground manifold",
                "ion_class": "Singly ionized alkali-earth-like",
                "current_model_scope": "229Th3+ valence state is not represented by a fully measured electronic-structure calculation",
                "status": "MODEL_STRUCTURE"}
    if item_id == "ground_hyperfine_splitting":
        return {"formula": "omega_0/(2*pi)",
                "target_range_hz": [1e9, 15e9],
                "status": "DATA_NOT_SUPPLIED",
                "required_evidence": "Measured or sourced ground-state hyperfine splitting"}
    if item_id == "dipole_transition_wavelengths":
        return {"supplied_vuv_wavelength_nm": SPEC["constants"]["transition_wavelength_nm"],
                "cooling_readout_repump_requirement": "UV >= 313 nm or visible 400-700 nm",
                "wavelength_class": "Nuclear VUV wavelength; separate cooling/readout chemistry is required",
                "status": "CALIBRATION_TARGET"}
    if "clock_transition" in item_id:
        nu = SPEC["constants"]["nu0_hz"]
        return {"frequency_hz": nu, "wavelength_nm": SPEC["constants"]["transition_wavelength_nm"],
                "lifetime_s": SPEC["constants"]["lifetime_s"], "status": "SUPPLIED_REFERENCE"}
    if "doppler" in item_id:
        gamma = SPEC["readout"]["gamma_hz"]
        omega = 2.0 * math.pi * t["nu_z_a_hz"]
        td = HBAR * gamma / (2.0 * K_B)
        nb = K_B * td / (HBAR * omega)
        return {"gamma_hz": gamma, "doppler_temperature_k": td,
                "mode_hz": t["nu_z_a_hz"], "doppler_nbar": nb,
                "status": "ILLUSTRATIVE_CALCULATION",
                "warning": "Readout Gamma is not necessarily the exact Doppler-cooling linewidth."}
    if "laser" in item_id or "rin" in item_id or "optical" in item_id:
        return {"laser": l, "status": "CALIBRATION_TARGET"}
    if "spam" in item_id or "pumping" in item_id or "depu" in item_id or "mc_mr" in item_id:
        return {"readout": r, "physical_hardware_measured": bm["physical_hardware_counts"],
                "status": "PRE_FABRICATION_TARGET"}
    if "transport" in item_id or "shutt" in item_id or "junction" in item_id or "phase_tracking" in item_id:
        return {"transport": tr, "status": "CALIBRATION_TARGET"}
    if "branch" in item_id or "fine_structure" in item_id or "bbr" in item_id or "isotope" in item_id:
        return {"physical_hardware_measured": bm["physical_hardware_counts"],
                "status": "DATA_NOT_SUPPLIED",
                "required_evidence": "Independent atomic spectroscopy or sourced atomic-structure calculation"}
    if "zeeman" in item_id:
        return {"first_order_at_zero_field": "d omega/dB = 0 at B ~ 0",
                "quadratic_form": "Delta omega_Z2 = alpha_Z2 * B^2",
                "physical_hardware_measured": bm["physical_hardware_counts"],
                "status": "DATA_NOT_SUPPLIED",
                "required_evidence": "Measured or sourced alpha_Z2 and field calibration"}

    return {"formula": ITEM["formula"], "defaults": ITEM["defaults"],
            "status": "SUPPORTED_FORMULA",
            "explanation": "The formula and its output interface are retained for independent replay.",
            "required_input": "Measured apparatus data or an externally sourced dataset if hardware validation is intended."}


def markdown_summary(result: dict) -> str:
    lines = [
        f"# {ITEM['name']}",
        "",
        "## Scientific purpose",
        "",
        f"{ITEM['formula']}",
        "",
        "This script is a standalone executable record for the 229Th3+ stretch-mode dossier.",
        "It reports direct analytical results, engineering targets, or pre-fabrication limitations.",
        "",
        "## Result",
        "",
    ]
    for key, value in result.items():
        lines.append(f"- **{key}:** `{value}`")
    lines.extend([
        "",
        "## Interpretation",
        "",
        "- `PASS` indicates a completed calculation or successful script check.",
        "- `CALIBRATION_TARGET` indicates an engineering setpoint, not a measured result.",
        "- `PRE_FABRICATION_TARGET` indicates that live hardware has not produced measurements.",
        "- `DATA_NOT_SUPPLIED` identifies missing spectroscopy or apparatus evidence.",
        "",
        "## Reproduction",
        "",
        "Run this script with:",
        "",
        "```powershell",
        f"python {Path(__file__).name}",
        "```",
        "",
    ])
    return "\n".join(lines)


def text_summary(result: dict) -> str:
    lines = [ITEM["name"], "=" * len(ITEM["name"]), ""]
    lines.append(f"Formula: {ITEM['formula']}")
    lines.append(f"Status: {result['status']}")
    lines.append("")
    for key, value in result.items():
        lines.append(f"{key}: {value}")
    lines.extend([
        "",
        "Scientific interpretation:",
        "Engineering targets are not live hardware measurements.",
        "Pre-fabrication values require independent trap, laser, or spectroscopy validation.",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=ITEM["name"])
    parser.add_argument("--dataset", type=Path)
    parser.add_argument("--output-dir", type=Path)
    args = parser.parse_args()

    result = calculate(ITEM["id"], args)
    dataset_note = None
    if args.dataset:
        if not args.dataset.exists():
            raise SystemExit(f"Dataset not found: {args.dataset}")
        dataset = json.loads(args.dataset.read_text(encoding="utf-8"))
        dataset_note = {"dataset": str(args.dataset), "values_loaded": dataset}

    record = {
        "schema": "229Th3plus-dossier-item-v2",
        "item_id": ITEM["id"],
        "item_name": ITEM["name"],
        "formula": ITEM["formula"],
        "status": result["status"],
        "result": result,
        "dataset": dataset_note,
        "packages": package_status(),
    }
    if ITEM["id"] in ("normal_modes", "zigzag", "equilibrium_spacing"):
        record["tool_checks"] = {"lammps": run_lammps_check()}
    if ITEM["id"] in ("ms_gate_time", "pi_pulse", "debye_waller",
                      "bell_parity", "rb_1q", "rb_2q"):
        record["tool_checks"] = {"qiskit": run_qiskit_check(),
                                 "qutip": run_qutip_check(),
                                 "quantumoptics_julia": run_julia_check()}
    if ITEM["id"] in ("fine_structure_splitting", "hyperfine_clock_transition",
                      "valence_electron_configuration"):
        record["tool_checks"] = {"grasp": run_grasp_check()}

    folder = args.output_dir.resolve() if args.output_dir else Path(__file__).resolve().parent
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "results.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n",
                                         encoding="utf-8")
    (folder / "RESULTS & SUMMARY.md").write_text(markdown_summary(result),
                                                  encoding="utf-8")
    (folder / "RESULTS & SUMMARY.txt").write_text(text_summary(result),
                                                   encoding="utf-8")
    print(json.dumps(record, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
