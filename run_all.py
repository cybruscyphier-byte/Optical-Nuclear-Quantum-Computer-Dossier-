from __future__ import annotations

import subprocess
import sys
from pathlib import Path


root = Path(__file__).resolve().parent
scripts = sorted(path for path in root.rglob("run.py")
                 if path.name == "run.py")
failed: list[str] = []

for script in scripts:
    proc = subprocess.run(
        [sys.executable, str(script), "--output-dir", str(script.parent)],
        check=False,
    )
    if proc.returncode:
        failed.append(str(script.relative_to(root)))

if failed:
    raise SystemExit("Failed scripts:\n" + "\n".join(failed))

for runner in (
    root / "build_section_summaries.py",
    root / "run_package_integration.py",
    root / "verify_dossier.py",
):
    if runner.exists():
        proc = subprocess.run([sys.executable, str(runner)], check=False)
        if proc.returncode:
            raise SystemExit(f"Post-run validation failed: {runner.name}")

print(f"All {len(scripts)} standalone Th229 dossier scripts passed.")
