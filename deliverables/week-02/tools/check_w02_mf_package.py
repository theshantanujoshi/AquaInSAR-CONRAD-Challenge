#!/usr/bin/env python3
"""Verify the AQS-W02-MF Week 2 reference-data package.

Standard library only. Run from anywhere:

    python deliverables/week-02/tools/check_w02_mf_package.py

Exit code 0 means every blocking check passed. Exit code 1 means at least one
blocking check failed. Warnings are reported but do not fail the run.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "deliverables/week-02/manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json"

GROUNDWATER = ROOT / "deliverables/week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv"
RAINFALL = ROOT / "deliverables/week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv"
WELLS = ROOT / "deliverables/week-02/data/AQS-W02-MF-well-inventory.v1.0.0.csv"

GROUNDWATER_HEADER = [
    "candidate_id", "candidate_label", "district", "district_role",
    "season_label", "observation_month", "wells_analysed", "depth_min_mbgl",
    "depth_max_mbgl", "pct_0_2_mbgl", "pct_2_5_mbgl", "pct_5_10_mbgl",
    "pct_10_20_mbgl", "pct_20_30_mbgl", "pct_30_45_mbgl", "pct_gt_45_mbgl",
    "source_id", "source_table", "source_page", "source_line",
]

RAINFALL_HEADER = [
    "candidate_id", "candidate_label", "district", "district_role",
    "data_status", "jan_mm", "feb_mm", "mar_mm", "apr_mm", "may_mm",
    "jun_mm", "jul_mm", "aug_mm", "sep_mm", "oct_mm", "nov_mm", "dec_mm",
    "annual_total_mm", "monsoon_mm", "non_monsoon_mm", "source_id",
    "source_table", "source_page", "source_line", "notes",
]

WELLS_HEADER = [
    "candidate_id", "candidate_label", "district", "district_role",
    "dug_wells", "piezometers", "total_stations", "source_id",
    "source_table", "source_page", "source_line", "notes",
]

EXPECTED_GROUNDWATER_COLUMNS = [
    "pct_0_2_mbgl", "pct_2_5_mbgl", "pct_5_10_mbgl", "pct_10_20_mbgl",
    "pct_20_30_mbgl", "pct_30_45_mbgl", "pct_gt_45_mbgl",
]

EXPECTED_CANDIDATES = {
    "C1": {"Baghpat", "Meerut", "Muzaffarnagar", "Saharanpur", "Shamli"},
    "C2": {"Gautam Buddha Nagar", "Ghaziabad", "Hapur"},
    "C3": {"Hardoi", "Kanpur Dehat", "Lucknow", "Unnao"},
    "C4": {"Jhansi", "Lalitpur"},
}

EXPECTED_SEASONS = ["2023-05", "2023-08", "2023-11", "2024-01"]

results: list[tuple[str, str, str]] = []


def record(status: str, check: str, detail: str = "") -> None:
    results.append((status, check, detail))


def section(title: str) -> None:
    print(f"\n== {title} ==")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def read_csv(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.reader(handle)
        records = list(reader)
    if not records:
        return [], []
    header = records[0]
    rows = [dict(zip(header, record)) for record in records[1:]]
    return header, rows


def check_row_widths(path: Path, expected_columns: int) -> list[int]:
    """Return 0-based data row indexes whose field count differs from the header."""
    with path.open("r", encoding="utf-8", newline="") as handle:
        records = list(csv.reader(handle))
    bad = []
    for index, record in enumerate(records[1:], start=2):
        if len(record) != expected_columns:
            bad.append(index)
    return bad


def as_float(value: str) -> float | None:
    value = (value or "").strip()
    if not value:
        return None
    return float(value)


def check_manifest() -> dict | None:
    section("Manifest")
    if not MANIFEST.exists():
        record("FAIL", "manifest exists", str(MANIFEST))
        return None

    try:
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        record("FAIL", "manifest JSON parses", f"{exc}")
        return None

    record("PASS", "manifest JSON parses", MANIFEST.name)

    required = [
        "manifest_id", "manifest_version", "task_id", "selection_state",
        "scope", "files", "raw_inputs", "datasets", "quality_findings", "claim_boundary",
    ]
    missing = [key for key in required if key not in manifest]
    if missing:
        record("FAIL", "required top-level keys", f"missing: {', '.join(missing)}")
    else:
        record("PASS", "required top-level keys", ", ".join(required))

    if manifest.get("selection_state", {}).get("pilot_region_selected") is False:
        record("PASS", "selection state is explicit", "pilot_region_selected=false")
    else:
        record("FAIL", "selection state is explicit", "pilot_region_selected is not false")

    datasets = manifest.get("datasets", [])
    if len(datasets) == 5:
        record("PASS", "dataset count", "5 datasets")
    else:
        record("FAIL", "dataset count", f"expected 5, found {len(datasets)}")

    packaged = [d for d in datasets if d.get("acquisition_status") == "packaged"]
    linked = [d for d in datasets if d.get("acquisition_status") == "linked_not_packaged"]
    if len(packaged) == 3 and len(linked) == 2:
        record("PASS", "acquisition status split", "3 packaged, 2 linked")
    else:
        record(
            "FAIL", "acquisition status split",
            f"packaged={len(packaged)}, linked={len(linked)}; expected 3 and 2",
        )

    finding_ids = [finding.get("id") for finding in manifest.get("quality_findings", [])]
    if len(finding_ids) == len(set(finding_ids)) and all(finding_ids):
        record("PASS", "quality finding IDs are unique", f"{len(finding_ids)} findings")
    else:
        record("FAIL", "quality finding IDs are unique", f"{finding_ids}")

    claims = manifest.get("claim_boundary", [])
    if len(claims) >= 8 and any("No pilot region is selected" in claim for claim in claims):
        record("PASS", "claim boundary is explicit", f"{len(claims)} statements")
    else:
        record("FAIL", "claim boundary is explicit", f"{len(claims)} statements")

    raw_inputs = manifest.get("raw_inputs", [])
    raw_missing = [
        item.get("source_id", "?")
        for item in raw_inputs
        if not all(item.get(key) for key in ("source_id", "title", "url", "committed_file"))
    ]
    if raw_inputs and not raw_missing:
        record("PASS", "raw inputs are documented", f"{len(raw_inputs)} raw input")
    else:
        record("FAIL", "raw inputs are documented", f"incomplete: {raw_missing}")

    draft = manifest.get("selection_state", {}).get("draft_decision")
    if draft:
        candidate = draft.get("selected_candidate")
        core = set(draft.get("core_districts", []))
        if candidate in EXPECTED_CANDIDATES and core and core <= EXPECTED_CANDIDATES[candidate]:
            record(
                "PASS",
                "conditional draft is consistent with candidate districts",
                f"{candidate}: {', '.join(sorted(core))}",
            )
        else:
            record(
                "FAIL",
                "conditional draft is consistent with candidate districts",
                f"{candidate}: {sorted(core)}",
            )

    return manifest


def check_files_and_hashes(manifest: dict) -> None:
    section("Files and hashes")
    file_entries = manifest.get("files", [])
    if not file_entries:
        record("FAIL", "manifest file list is non-empty", "")
        return

    for entry in file_entries:
        path_text = entry.get("path", "")
        path = ROOT / path_text
        if not path.exists():
            record("FAIL", "declared file exists", path_text)
            continue
        record("PASS", "declared file exists", path_text)

        expected_hash = entry.get("sha256")
        if expected_hash:
            actual_hash = sha256(path)
            if actual_hash == expected_hash.upper():
                record("PASS", "sha256 matches", path.name)
            else:
                record(
                    "FAIL", "sha256 matches",
                    f"{path.name}: expected {expected_hash}, got {actual_hash}",
                )


def check_headers_and_rows() -> tuple[list[dict[str, str]], list[dict[str, str]], list[dict[str, str]]]:
    section("CSV headers and row counts")

    groundwater_header, groundwater_rows = read_csv(GROUNDWATER)
    rainfall_header, rainfall_rows = read_csv(RAINFALL)
    wells_header, wells_rows = read_csv(WELLS)

    for label, actual, expected in [
        ("groundwater header", groundwater_header, GROUNDWATER_HEADER),
        ("rainfall header", rainfall_header, RAINFALL_HEADER),
        ("well inventory header", wells_header, WELLS_HEADER),
    ]:
        if actual == expected:
            record("PASS", label, f"{len(actual)} columns")
        else:
            record("FAIL", label, f"actual={actual}")

    for label, rows, expected_count in [
        ("groundwater row count", groundwater_rows, 60),
        ("rainfall row count", rainfall_rows, 15),
        ("well inventory row count", wells_rows, 16),
    ]:
        if len(rows) == expected_count:
            record("PASS", label, str(expected_count))
        else:
            record("FAIL", label, f"expected {expected_count}, found {len(rows)}")

    for label, path, columns in [
        ("groundwater row widths", GROUNDWATER, len(GROUNDWATER_HEADER)),
        ("rainfall row widths", RAINFALL, len(RAINFALL_HEADER)),
        ("well inventory row widths", WELLS, len(WELLS_HEADER)),
    ]:
        bad = check_row_widths(path, columns)
        if bad:
            record("FAIL", label, f"rows with wrong field count (line numbers): {bad}")
        else:
            record("PASS", label, f"all rows have {columns} fields")

    return groundwater_rows, rainfall_rows, wells_rows


def check_groundwater(rows: list[dict[str, str]]) -> None:
    section("Groundwater records")

    failures: list[str] = []
    percentage_failures: list[str] = []

    for row in rows:
        key = f"{row['district']} {row['observation_month']}"
        try:
            minimum = as_float(row["depth_min_mbgl"])
            maximum = as_float(row["depth_max_mbgl"])
            wells = int(row["wells_analysed"])
        except (TypeError, ValueError):
            failures.append(f"{key}: non-numeric depth or well count")
            continue

        if minimum is None or maximum is None or minimum > maximum:
            failures.append(f"{key}: min {minimum} > max {maximum}")
        if wells <= 0:
            failures.append(f"{key}: wells_analysed={wells}")

        percentages = [as_float(row[column]) for column in EXPECTED_GROUNDWATER_COLUMNS]
        if any(value is None for value in percentages):
            percentage_failures.append(f"{key}: missing percentage bin")
        else:
            total = sum(percentages)
            if abs(total - 100.0) > 0.5:
                percentage_failures.append(f"{key}: bins sum to {total:.2f}")

    record("PASS" if not failures else "FAIL", "depth minima <= maxima and wells > 0", "; ".join(failures) or "all rows")
    record("PASS" if not percentage_failures else "FAIL", "depth-bin percentages sum to 100 +/- 0.5", "; ".join(percentage_failures) or "all rows")

    present = {(row["candidate_id"], row["district"], row["observation_month"]) for row in rows}
    expected = {
        (candidate, district, season)
        for candidate, districts in EXPECTED_CANDIDATES.items()
        for district in districts
        for season in EXPECTED_SEASONS
    }
    missing = sorted(expected - present)
    if not missing:
        record("PASS", "candidate district-season coverage", f"{len(expected)} rows")
    else:
        record("FAIL", "candidate district-season coverage", f"missing: {missing}")

    duplicates = len(rows) - len(present)
    if duplicates == 0:
        record("PASS", "no duplicate candidate/district/season rows", "0 duplicates")
    else:
        record("FAIL", "no duplicate candidate/district/season rows", f"{duplicates} duplicates")

    adjacent = [row for row in rows if row["district_role"] == "adjacent_context"]
    if len(adjacent) == 4 and all(row["district"] == "Kanpur Nagar" and row["candidate_id"] == "C3" for row in adjacent):
        record("PASS", "adjacent context is labelled", "Kanpur Nagar (4 rows)")
    else:
        record("FAIL", "adjacent context is labelled", f"{len(adjacent)} rows")

    candidate_districts = {row["district"] for row in rows if row["district_role"] == "candidate"}
    if len(candidate_districts) == 14:
        record("PASS", "candidate district count excludes adjacent context", "14")
    else:
        record("FAIL", "candidate district count excludes adjacent context", f"{len(candidate_districts)}")

    spot_checks = {
        ("Baghpat", "2023-05"): (6, 10.59, 29.42),
        ("Lucknow", "2023-11"): (22, 1.58, 41.49),
        ("Jhansi", "2024-01"): (20, 1.56, 21.22),
    }
    spot_failures = []
    for key, (wells, minimum, maximum) in spot_checks.items():
        match = next((row for row in rows if (row["district"], row["observation_month"]) == key), None)
        if match is None:
            spot_failures.append(f"{key}: missing")
            continue
        actual = (int(match["wells_analysed"]), float(match["depth_min_mbgl"]), float(match["depth_max_mbgl"]))
        if actual != (wells, minimum, maximum):
            spot_failures.append(f"{key}: expected {(wells, minimum, maximum)}, got {actual}")
    record("PASS" if not spot_failures else "FAIL", "groundwater spot checks", "; ".join(spot_failures) or "3 rows match")


def rainfall_provenance_errors(rows: list[dict[str, str]]) -> list[str]:
    """Reject district assignments not supported by the preserved source row."""
    raw = (ROOT / "deliverables/week-02/raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt").read_text(encoding="utf-8").splitlines()
    errors = []
    for row in rows:
        if row["data_status"] != "Available":
            continue
        try:
            index = int(row["source_line"]) - 1
            if not 0 <= index < len(raw):
                raise ValueError("source line outside extract")
            # Gautam Buddha Nagar wraps onto the preceding line in Table 2.
            source = " ".join(raw[max(0, index - 1):index + 1])
            normalise = lambda value: re.sub(r"[^a-z]", "", value.lower())
            if normalise(row["district"]) not in normalise(source):
                errors.append(f"{row['district']}: source line {index + 1} does not establish this district")
        except (ValueError, KeyError):
            errors.append(f"{row['district']}: invalid source line")
    return errors


def check_rainfall(rows: list[dict[str, str]]) -> None:
    section("Rainfall records")
    provenance_errors = rainfall_provenance_errors(rows)
    record("FAIL" if provenance_errors else "PASS", "rainfall district identity matches preserved source",
           "; ".join(provenance_errors) or "all available rows")

    month_columns = ["jan_mm", "feb_mm", "mar_mm", "apr_mm", "may_mm", "jun_mm", "jul_mm", "aug_mm", "sep_mm", "oct_mm", "nov_mm", "dec_mm"]
    monsoon_columns = ["jun_mm", "jul_mm", "aug_mm", "sep_mm"]

    annual_failures: list[str] = []
    monsoon_failures: list[str] = []
    non_monsoon_failures: list[str] = []

    available = [row for row in rows if row["data_status"] == "Available"]
    for row in available:
        key = f"{row['district']} 2023"
        monthly = [as_float(row[column]) for column in month_columns]
        annual = as_float(row["annual_total_mm"])
        monsoon = as_float(row["monsoon_mm"])
        non_monsoon = as_float(row["non_monsoon_mm"])

        if any(value is None for value in monthly) or annual is None or monsoon is None or non_monsoon is None:
            annual_failures.append(f"{key}: missing monthly or total value")
            continue

        monthly_sum = sum(monthly)
        if abs(monthly_sum - annual) > 0.05:
            annual_failures.append(f"{key}: monthly sum {monthly_sum:.2f} vs annual {annual:.2f}")

        monsoon_sum = sum(as_float(row[column]) for column in monsoon_columns)
        if abs(monsoon_sum - monsoon) > 0.05:
            monsoon_failures.append(f"{key}: monsoon sum {monsoon_sum:.2f} vs printed {monsoon:.2f}")

        if abs((annual - monsoon) - non_monsoon) > 0.05:
            non_monsoon_failures.append(f"{key}: annual-minus-monsoon {annual - monsoon:.2f} vs printed {non_monsoon:.2f}")

    record("PASS" if not annual_failures else "FAIL", "monthly rainfall sums to annual total", "; ".join(annual_failures) or f"{len(available)} rows")
    record("PASS" if not monsoon_failures else "FAIL", "monsoon component reconciles", "; ".join(monsoon_failures) or f"{len(available)} rows")
    record("PASS" if not non_monsoon_failures else "FAIL", "non-monsoon component reconciles", "; ".join(non_monsoon_failures) or f"{len(available)} rows")

    missing_rows = [row for row in rows if row["data_status"] == "Missing"]
    if len(missing_rows) == 2 and {row["district"] for row in missing_rows} == {"Shamli", "Hapur"}:
        record("PASS", "missing rainfall row is explicit", "Shamli and Hapur marked Missing")
    else:
        record("FAIL", "missing rainfall row is explicit", f"{len(missing_rows)} missing rows")

    spot_checks = {
        "Baghpat": (797.08, 674.39, 122.69),
        "Meerut": (1101.1, 908.53, 192.61),
        "Jhansi": (721.45, 679.17, 42.28),
    }
    spot_failures = []
    for district, expected in spot_checks.items():
        row = next((item for item in rows if item["district"] == district), None)
        if row is None:
            spot_failures.append(f"{district}: missing")
            continue
        actual = (float(row["annual_total_mm"]), float(row["monsoon_mm"]), float(row["non_monsoon_mm"]))
        if actual != expected:
            spot_failures.append(f"{district}: expected {expected}, got {actual}")
    record("PASS" if not spot_failures else "FAIL", "rainfall spot checks", "; ".join(spot_failures) or "3 districts match")


def check_wells(rows: list[dict[str, str]]) -> None:
    section("Monitoring-well inventory")

    failures: list[str] = []
    for row in rows:
        try:
            dug = int(row["dug_wells"])
            piezometers = int(row["piezometers"])
            total = int(row["total_stations"])
        except ValueError:
            failures.append(f"{row['district']}: non-integer count")
            continue
        if dug + piezometers != total:
            failures.append(f"{row['district']}: {dug} + {piezometers} != {total}")

    record("PASS" if not failures else "FAIL", "total stations equal DW + PZ", "; ".join(failures) or "all rows")

    statewide = [row for row in rows if row["candidate_id"] == "ALL"]
    if len(statewide) == 1:
        row = statewide[0]
        actual = (int(row["dug_wells"]), int(row["piezometers"]), int(row["total_stations"]))
        if actual == (838, 356, 1194):
            record("PASS", "statewide grand total", "838 DW + 356 PZ = 1194")
        else:
            record("FAIL", "statewide grand total", f"got {actual}")
    else:
        record("FAIL", "statewide grand total", f"{len(statewide)} statewide rows")


def check_coverage_signal(groundwater_rows: list[dict[str, str]], well_rows: list[dict[str, str]]) -> None:
    section("Coverage signal (warnings only)")

    installed = {
        row["district"]: int(row["total_stations"])
        for row in well_rows
        if row["district_role"] in {"candidate", "adjacent_context"}
    }

    exceedances = []
    for row in groundwater_rows:
        district = row["district"]
        analysed = int(row["wells_analysed"])
        total = installed.get(district)
        if total is not None and analysed > total:
            exceedances.append(f"{district} {row['observation_month']}: {analysed} analysed > {total} installed")

    if exceedances:
        record("WARN", "analysed wells can exceed Table 1 inventory", "; ".join(sorted(set(exceedances))))
    else:
        record("PASS", "analysed wells do not exceed Table 1 inventory", "all rows")

    single_well = sorted({
        f"{row['district']} {row['observation_month']}"
        for row in groundwater_rows
        if int(row["wells_analysed"]) == 1
    })
    if single_well:
        record("WARN", "single-well district-seasons", ", ".join(single_well))
    else:
        record("PASS", "no single-well district-seasons", "")


def main() -> int:
    print("AQS-W02-MF package verification")
    print(f"Repository root: {ROOT}")

    manifest = check_manifest()
    if manifest is None:
        print_summary()
        return 1

    check_files_and_hashes(manifest)
    groundwater_rows, rainfall_rows, well_rows = check_headers_and_rows()
    check_groundwater(groundwater_rows)
    check_rainfall(rainfall_rows)
    check_wells(well_rows)
    check_coverage_signal(groundwater_rows, well_rows)

    return print_summary()


def print_summary() -> int:
    passed = sum(1 for status, _, _ in results if status == "PASS")
    warned = sum(1 for status, _, _ in results if status == "WARN")
    failed = sum(1 for status, _, _ in results if status == "FAIL")

    print("\n== Summary ==")
    for status, check, detail in results:
        suffix = f" - {detail}" if detail else ""
        print(f"[{status}] {check}{suffix}")

    print(f"\nPASS={passed} WARN={warned} FAIL={failed} TOTAL={len(results)}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
