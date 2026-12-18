from __future__ import annotations

import json
from pathlib import Path


root = Path(__file__).resolve().parent
required = ("run.py", "item.json", "parameters.json", "results.json",
            "RESULTS & SUMMARY.md", "RESULTS & SUMMARY.txt",
            "README.md", "SOURCE NOTES.txt")
section_names = {
    "ATOMIC STRUCTURE & ISOTOPE SELECTION CRITERIA",
    "TRAP CONFINEMENT, VACUUM & MOTIONAL PHYSICS",
    "COOLING & MOTIONAL STATE VERIFICATION",
    "QCCD TRANSPORT & SHUTTLING VERIFICATION (QUANTINUUM-STYLE)",
    "LASER, OPTICS & CONTROL SYSTEM SPECIFICATIONS",
    "COHERENCE & SPAM VERIFICATION METRICS",
    "GATE OPERATION & NOISE BUDGET EQUATIONS (SIMULATION VERIFICATION)",
    "SYSTEM-LEVEL BENCHMARKING & VERIFICATION PROTOCOLS",
}
sections = sorted(path for path in root.iterdir()
                  if path.is_dir() and path.name in section_names)
errors = []
item_count = 0
json_count = 0

for section in sections:
    for item_dir in sorted(path for path in section.iterdir() if path.is_dir()):
        if not (item_dir / "run.py").exists():
            continue
        item_count += 1
        for name in required:
            if not (item_dir / name).exists():
                errors.append(f"{item_dir.relative_to(root)} missing {name}")
        for json_file in item_dir.glob("*.json"):
            json_count += 1
            try:
                json.loads(json_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"{json_file.relative_to(root)} invalid JSON: {exc}")
        item_json = item_dir / "item.json"
        result_json = item_dir / "results.json"
        if item_json.exists() and result_json.exists():
            item = json.loads(item_json.read_text(encoding="utf-8"))
            result = json.loads(result_json.read_text(encoding="utf-8"))
            if result.get("item_id") != item.get("id"):
                errors.append(f"{item_dir.relative_to(root)} item_id mismatch")

if len(sections) != 8:
    errors.append(f"Expected 8 sections, found {len(sections)}")
if item_count != 95:
    errors.append(f"Expected 95 item scripts, found {item_count}")

record = {
    "verification_status": "PASS" if not errors else "FAIL",
    "sections": len(sections),
    "item_folders": item_count,
    "json_files_checked": json_count,
    "errors": errors,
}
(root / "DOSSIER VERIFICATION STATUS.json").write_text(
    json.dumps(record, indent=2, sort_keys=True) + "\n",
    encoding="utf-8",
)
print(json.dumps(record, indent=2, sort_keys=True))
if errors:
    raise SystemExit(1)
