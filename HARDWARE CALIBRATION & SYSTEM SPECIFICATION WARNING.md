# HARDWARE CALIBRATION AND SYSTEM SPECIFICATION WARNING

229Th3+ HARDWARE CALIBRATION AND SYSTEM SPECIFICATION WARNING  
  
1. SCOPE AND STATUS  
This dossier documents an operating-point proposal and analytical simulation framework  
for a 229Th3+ three-ion, stretch-mode N-QCCD architecture.  
  
2. FUNDAMENTAL CALCULATIONS  
Mass, charge, Coulomb spacing, analytical mode scaling and heating relationships are  
directly calculable when the supplied assumptions are retained. They are not proof of  
fabricated-device performance.  
  
3. ENGINEERING CALIBRATION SETPOINTS  
Vacuum pressure, RF/DC voltages, linewidth, RIN, micromotion, heating PSD, readout  
thresholds, coherence targets and shuttling waveforms are calibration targets. They  
become measurements only after instrumented live-trap data is recorded.  
  
4. PRE-FABRICATION BENCHMARK STATUS  
Physical measured hardware count is zero. Simulated QST, QND histograms and gate  
benchmarks are target calculations. They must not be presented as measured hardware.  
  
5. CALIBRATION ACCEPTANCE REQUIREMENTS  
Record the instrument, raw data, uncertainty, calibration date, operator, testbed  
identifier, software version and script hash. Independent replay is required before  
acceptance.  
  
6. N-QCCD TRANSPORT  
Minimum-jerk waveforms, zone-hop distances, timing and DAC requirements are control  
design values. Final heating and swap fidelity require calibrated transport data.  
  
7. SOFTWARE STACK  
NumPy/SciPy provide the analytical core. LAMMPS supports ion-motion diagnostics.  
Qiskit, Qiskit Aer and QuTiP support circuit/open-system simulations. QuantumOptics.jl  
supports Julia dynamics. GRASP is available for explicitly formulated atomic-structure  
calculations. None of these tools turns a target into a measured hardware result.  
