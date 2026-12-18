from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


root = Path(__file__).resolve().parent
record = {
    "physical_hardware_counts": 0,
    "calibration_status": "Engineering targets and simulations; no live hardware certification",
    "checks": {},
}

checks = {
    "numpy_scipy": [sys.executable, "-c", "import numpy, scipy; print('numpy',numpy.__version__,'scipy',scipy.__version__)"],
    "lammps": [sys.executable, "-c", "from lammps import lammps; l=lammps(cmdargs=['-log','none','-screen','none']); print(l.version()); l.close()"],
    "qiskit": [sys.executable, "-c", "import qiskit; from qiskit import QuantumCircuit; c=QuantumCircuit(1); c.h(0); print(qiskit.__version__,dict(c.count_ops()))"],
    "qiskit_aer": [sys.executable, "-c", "from qiskit import QuantumCircuit; from qiskit_aer import AerSimulator; c=QuantumCircuit(1,1); c.x(0); c.measure(0,0); r=AerSimulator().run(c,shots=100).result(); print(r.get_counts())"],
    "qutip": [sys.executable, "-c", "import qutip; s=qutip.basis(2,0); print(qutip.__version__,qutip.sigmax()*s)"],
    "grasp": ["wsl.exe", "-d", "Ubuntu", "--", "test", "-x", "/root/grasp/bin/hf"],
}

for name, command in checks.items():
    try:
        proc = subprocess.run(command, capture_output=True, text=True, timeout=120)
        record["checks"][name] = {
            "status": "PASS" if proc.returncode == 0 else "IMPORT_BLOCKED",
            "output": proc.stdout.strip(),
            "error": proc.stderr.strip(),
        }
    except subprocess.TimeoutExpired:
        record["checks"][name] = {"status": "IMPORT_BLOCKED", "error": "Execution exceeded 120 seconds"}
    except Exception as exc:
        record["checks"][name] = {"status": "IMPORT_BLOCKED", "error": f"{type(exc).__name__}: {exc}"}

julia = r"C:\Users\hp\AppData\Local\Programs\Julia-1.13.5\bin\julia.exe"
project = r"C:\Users\hp\.copilot\chats\f0e9f5b0-2c55-42eb-a206-df160c105999\th229_sim\julia"
script = r"C:\Users\hp\.copilot\chats\f0e9f5b0-2c55-42eb-a206-df160c105999\th229_sim\julia\smoke_quantumoptics.jl"
try:
    proc = subprocess.run([julia, f"--project={project}", script],
                          capture_output=True, text=True, timeout=180)
    record["checks"]["quantumoptics_julia"] = {
        "status": "PASS" if proc.returncode == 0 else "IMPORT_BLOCKED",
        "output": proc.stdout.strip(),
        "error": proc.stderr.strip(),
    }
except subprocess.TimeoutExpired:
    record["checks"]["quantumoptics_julia"] = {"status": "IMPORT_BLOCKED", "error": "Execution exceeded 180 seconds"}
except Exception as exc:
    record["checks"]["quantumoptics_julia"] = {"status": "IMPORT_BLOCKED", "error": f"{type(exc).__name__}: {exc}"}

(root / "PACKAGE INTEGRATION STATUS.json").write_text(
    json.dumps(record, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
print(json.dumps(record, indent=2, sort_keys=True))
