from __future__ import annotations

import json
from pathlib import Path


root = Path(__file__).resolve().parent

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

for section in sorted(path for path in root.iterdir()
                     if path.is_dir() and path.name in section_names):
    records = []
    for result_file in sorted(section.glob("*/results.json")):
        try:
            records.append(json.loads(result_file.read_text(encoding="utf-8")))
        except json.JSONDecodeError:
            continue

    status_counts = {}
    for record in records:
        status = str(record.get("status", "UNKNOWN"))
        status_counts[status] = status_counts.get(status, 0) + 1

    lines = [
        f"# {section.name}",
        "",
        "## Consolidated verification summary",
        "",
        f"- Items run: `{len(records)}`",
        "- Physical measured hardware counts: `0`",
        "- Scientific status: `PRE-FABRICATION DOSSIER`",
        "",
        "## Status distribution",
        "",
    ]
    for status in sorted(status_counts):
        lines.append(f"- `{status}`: {status_counts[status]} items")
    lines.extend(["", "## Item results", ""])

    for record in records:
        lines.append(f"### {record['item_name']}")
        lines.append("")
        lines.append(f"- Item ID: `{record['item_id']}`")
        lines.append(f"- Formula or requirement: `{record['formula']}`")
        lines.append(f"- Status: `{record['status']}`")
        for key, value in record["result"].items():
            if key != "status":
                lines.append(f"- {key}: `{value}`")
        lines.append("")

    (section / "RESULTS & SUMMARY.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )

    text_lines = [
        section.name,
        "=" * len(section.name),
        "",
        f"Items run: {len(records)}",
        "Physical measured hardware counts: 0",
        "Scientific status: PRE-FABRICATION DOSSIER",
        "",
        "Status distribution:",
    ]
    for status in sorted(status_counts):
        text_lines.append(f"- {status}: {status_counts[status]} items")
    text_lines.extend(["", "Item results:"])
    for record in records:
        text_lines.append("")
        text_lines.append(record["item_name"])
        text_lines.append(f"- Item ID: {record['item_id']}")
        text_lines.append(f"- Formula or requirement: {record['formula']}")
        text_lines.append(f"- Status: {record['status']}")
        for key, value in record["result"].items():
            if key != "status":
                text_lines.append(f"- {key}: {value}")
    (section / "RESULTS & SUMMARY.txt").write_text(
        "\n".join(text_lines) + "\n", encoding="utf-8"
    )

print("Updated 8 section consolidated summaries.")

