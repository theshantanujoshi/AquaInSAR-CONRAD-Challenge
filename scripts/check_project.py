"""Run offline project checks using only Python's standard library.

Usage: python scripts/check_project.py [--structure-only]
"""

from __future__ import annotations

import argparse
import csv
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def check_structure() -> list[str]:
    errors: list[str] = []
    documents = [ROOT / "README.md"]
    for directory in ("docs", "planning", "software", "deliverables"):
        documents.extend(sorted((ROOT / directory).rglob("*.md")))
    for path in documents:
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^\s)]+)\)", text):
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            destination = path.parent / unquote(parsed.path)
            if not destination.exists():
                errors.append(f"{path.relative_to(ROOT)}: missing link target {target}")

    with (ROOT / "planning/weekly-subtasks.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    ids = [row["Subtask ID"] for row in rows]
    if len(rows) != 140 or len(set(ids)) != len(ids):
        errors.append("Planning CSV must retain 140 unique subtask IDs")
    parents = {row["Parent Task ID"] for row in rows}
    if len(parents) != 35:
        errors.append("Planning CSV must retain 35 parent deliverables")
    if any(row["Owner"] not in {"SJ", "MF", "AC", "AP"} for row in rows):
        errors.append("Planning CSV contains an inactive or unknown owner")
    transferred = [row for row in rows if re.fullmatch(r"AQS-W\d{2}-AV-\d{2}", row["Subtask ID"])]
    if len(transferred) != 28 or any(row["Owner"] != "SJ" for row in transferred):
        errors.append("All 28 legacy AV subtasks must remain assigned to SJ")

    plan = (ROOT / "planning/plan.md").read_text(encoding="utf-8")
    owners = dict(re.findall(r"^\| (AQS-W\d{2}-[A-Z]+) \| ([A-Z]+)\b", plan, re.MULTILINE))
    if set(owners) != parents:
        errors.append("Plan and CSV parent task IDs differ")
    for row in rows:
        if owners.get(row["Parent Task ID"]) != row["Owner"]:
            errors.append(f"Owner differs between plan and CSV: {row['Subtask ID']}")
    breakdown = (ROOT / "planning/weekly-breakdown.md").read_text(encoding="utf-8")
    breakdown_ids = re.findall(r"\*\*(AQS-W\d{2}-[A-Z]+-\d{2}):\*\*", breakdown)
    if len(breakdown_ids) != len(ids) or set(breakdown_ids) != set(ids):
        errors.append("Breakdown and CSV subtask IDs differ")
    for name in ("todo.md", "weekly-breakdown.md"):
        text = (ROOT / "planning" / name).read_text(encoding="utf-8")
        for parent in sorted(parents):
            lines = [line for line in text.splitlines() if parent in line and re.search(r"\([A-Z]+\)", line)]
            if len(lines) != 1 or f"({owners.get(parent)})" not in lines[0]:
                errors.append(f"{name}: missing or inconsistent owner for {parent}")
    return errors


def run_checks() -> int:
    checks: list[tuple[list[str], str | None]] = []
    for week, version, module in (
        ("W1", "0.9.0", "aquainsar_w1.contract_tools"),
        ("W2", "1.0.0", "aquainsar_w2.ingest"),
    ):
        package = f"software/AquaInSAR_{week}"
        checks.extend([
            (["-m", module, "check-contract", "--contract",
              f"{package}/contracts/AquaInSAR_Data_Contract_v{version}.json"], f"{package}/src"),
            (["-m", "unittest", "discover", "-s", f"{package}/tests", "-v"], None),
        ])
    checks.extend([
        (["-m", "unittest", "discover", "-s", "software/AC_W3_W6/tests", "-v"], None),
        (["deliverables/week-02/tools/check_w02_mf_package.py"], None),
        (["-m", "unittest", "discover", "-s", "deliverables/week-02/tools",
          "-p", "test_mf_*.py", "-v"], None),
    ])
    for arguments, source in checks:
        env = os.environ.copy()
        if source:
            env["PYTHONPATH"] = str(ROOT / source)
        print("Running: python " + " ".join(arguments), flush=True)
        result = subprocess.run([sys.executable, *arguments], cwd=ROOT, env=env)
        if result.returncode:
            return result.returncode
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--structure-only", action="store_true")
    args = parser.parse_args()
    errors = check_structure()
    for error in errors:
        print("ERROR: " + error, file=sys.stderr)
    if errors:
        return 1
    print("PASS: local Markdown links and planning ownership/IDs", flush=True)
    return 0 if args.structure_only else run_checks()


if __name__ == "__main__":
    raise SystemExit(main())
