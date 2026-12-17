"""Build the AQS-W03-MF cleaned working copies from received, unchanged inputs.

Run from any directory:
    python deliverables/week-03/mf/tools/build_w03_mf_package.py

The script only writes inside deliverables/week-03/mf/. It never edits a received
input. Recorded SHA-256 values make that immutability checkable downstream.
"""

from __future__ import annotations

import csv
import hashlib
import json
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MF = ROOT / "deliverables/week-03/mf"
DATA = MF / "data"
MANIFEST = MF / "manifest"

CORE_DISTRICTS = ["Baghpat", "Shamli", "Muzaffarnagar"]
CONTEXT_DISTRICTS = ["Meerut", "Saharanpur"]
C1_DISTRICTS = CORE_DISTRICTS + CONTEXT_DISTRICTS

INPUTS = {
    "I01": {
        "title": "CGWB UP Year Book 2023-24 extracted text (received unchanged from W02)",
        "path": "deliverables/week-02/raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt",
        "role": "raw_source_extract",
        "source_url": "https://cgwb.gov.in/cgwbpnm/public/publication-detail/1730",
        "notes": "Original PDF is not committed because redistribution terms are unstated.",
    },
    "I02": {
        "title": "W02 groundwater-level summary v1.0.0",
        "path": "deliverables/week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv",
        "role": "received_working_input",
        "source_url": "deliverables/week-02/AQS-W02-MF-reference-data-package.md",
        "notes": "60 district-season rows; source lines trace to I01.",
    },
    "I03": {
        "title": "W02 rainfall 2023 v1.0.0",
        "path": "deliverables/week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv",
        "role": "received_working_input",
        "source_url": "deliverables/week-02/AQS-W02-MF-reference-data-package.md",
        "notes": "15 district rows; Hapur is Missing after the 2026-12-11 correction.",
    },
    "I04": {
        "title": "W02 monitoring-well inventory v1.0.0",
        "path": "deliverables/week-02/data/AQS-W02-MF-well-inventory.v1.0.0.csv",
        "role": "received_working_input",
        "source_url": "deliverables/week-02/AQS-W02-MF-reference-data-package.md",
        "notes": "16 rows including statewide cross-check; counts as on 2023-03-31.",
    },
    "I05": {
        "title": "Week 1 MF candidate matrix and source inventory",
        "path": "deliverables/week-01/AQS-W01-MF-candidate-matrix-source-inventory.md",
        "role": "hydrogeology_context",
        "source_url": "deliverables/week-01/AQS-W01-MF-candidate-matrix-source-inventory.md",
        "notes": "Records [S8] NAQUIM aquifer descriptions and the source-availability claim boundary.",
    },
    "I06": {
        "title": "Historical CGWB district-campaign aggregates",
        "path": "software/historical_model/history.csv",
        "role": "received_derived_input",
        "source_url": "software/historical_model/README.md",
        "notes": "Derived by another owner from five pinned CGWB PDFs; counts and deep-share only, no head values.",
    },
    "I07": {
        "title": "Historical CGWB PDF provenance and hashes",
        "path": "software/historical_model/sources.json",
        "role": "provenance",
        "source_url": "software/historical_model/README.md",
        "notes": "URLs, SHA-256 values, page counts and extraction counts for I06.",
    },
    "I08": {
        "title": "Week 3 SJ feasibility gate and blocker log",
        "path": "deliverables/week-03/AQS-W03-SJ-feasibility-gate-2026-12-11.md",
        "role": "decision_context",
        "source_url": "deliverables/week-03/AQS-W03-SJ-feasibility-gate.md",
        "notes": "Records No-go/Defer for a measured C1 pilot and the B03-01 boundary blocker.",
    },
    "I09": {
        "title": "W02 MF dataset manifest v1.0.0",
        "path": "deliverables/week-02/manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json",
        "role": "provenance",
        "source_url": "deliverables/week-02/AQS-W02-MF-reference-data-package.md",
        "notes": "Source access, permissions and W02 claim boundary inherited by this package.",
    },
}

TRANSFORMATIONS = [
    {
        "id": "T01",
        "name": "Input freeze",
        "rule": "Read received files only; record SHA-256 and byte counts; write exclusively under deliverables/week-03/mf/.",
        "outputs": "manifest.inputs",
    },
    {
        "id": "T02",
        "name": "C1 scope filter",
        "rule": "Keep candidate C1 only. Baghpat, Shamli and Muzaffarnagar are boundary_status=core; Meerut and Saharanpur are envelope_context. All C2-C4 rows are excluded.",
        "outputs": "groundwater, rainfall, wells, coverage",
    },
    {
        "id": "T03",
        "name": "Identifier normalization",
        "rule": "Mint deterministic record_id values and retain source_dataset/source_line. No station identifier is invented where the source gives only a district aggregate; station_id is empty with an explicit status.",
        "outputs": "all cleaned tables",
    },
    {
        "id": "T04",
        "name": "Depth unit normalization",
        "rule": "Keep depth-positive-down in metres below ground level (m bgl). Do not convert to hydraulic head or elevation above datum. Preserve all seven source depth bins as a JSON object.",
        "outputs": "groundwater",
    },
    {
        "id": "T05",
        "name": "Timestamp normalization",
        "rule": "Source YYYY-MM values become the first day of that month, tagged timestamp_basis=month_start_proxy. The original season_label is preserved. No exact observation day is implied.",
        "outputs": "groundwater, rainfall, reference series",
    },
    {
        "id": "T06",
        "name": "Rainfall reshape",
        "rule": "Convert the twelve wide monthly columns into long rows with variable=rainfall_monthly_mm and unit=mm. Retain the printed annual total and monthly-sum note in the coverage summary.",
        "outputs": "rainfall, reference series",
    },
    {
        "id": "T07",
        "name": "Blank PZ-cell encoding",
        "rule": "Where the printed piezometer cell is blank and the printed total equals the dug-well count, encode 0 with count_basis=blank_cell_total_equals_dw_inferred_zero and a quality flag. Zero is not used as a generic missing-value code.",
        "outputs": "wells",
    },
    {
        "id": "T08",
        "name": "Historical campaign decode",
        "rule": "Map season codes 0/1/2/3 to January / pre-monsoon (Apr-Jun) / August / post-monsoon (Oct-Dec) windows from I07. Compute deep share as 100 * locations_ge20 / locations. No groundwater-head value is created.",
        "outputs": "reference series",
    },
    {
        "id": "T09",
        "name": "Missingness encoding",
        "rule": "Use empty values with data_status=Missing and a reason. Do not substitute Shamli rainfall, invent station IDs, or fill gaps. Flag single-well and analysed-count-exceeds-inventory cases.",
        "outputs": "all cleaned tables",
    },
    {
        "id": "T10",
        "name": "CRS and geometry handling",
        "rule": "No received input contains station coordinates or boundary geometry. Leave crs empty and set crs_status=not_supplied_no_geometry. Record EPSG:4326/32643 only as an unconfirmed W02 proposal, never as an applied transformation.",
        "outputs": "all cleaned tables, manifest",
    },
    {
        "id": "T11",
        "name": "Reference-series inclusion rule",
        "rule": "Include only 2023 monthly rainfall for the four districts with values and 2004-2024 historical campaign counts/deep share for five C1 districts. Do not turn the four seasonal 2023-24 depth snapshots into a groundwater-level time series.",
        "outputs": "reference series",
    },
]

GW_FIELDS = [
    "record_id", "candidate_id", "district", "district_role", "boundary_status",
    "source_dataset", "source_record", "observation_date", "timestamp_basis",
    "season_code", "season_label", "depth_unit", "depth_min_m_bgl", "depth_max_m_bgl",
    "depth_bins_pct_json", "wells_analysed", "station_id", "station_id_status",
    "crs", "crs_status", "source_id", "source_table", "source_page", "source_line",
    "transformation_ids", "quality_flags",
]

RAIN_FIELDS = [
    "record_id", "candidate_id", "district", "district_role", "boundary_status",
    "observation_date", "timestamp_basis", "observation_month", "variable", "value",
    "unit", "data_status", "missing_reason", "season_group", "station_id",
    "station_id_status", "crs", "crs_status", "source_id", "source_table",
    "source_page", "source_line", "source_value_note", "transformation_ids", "quality_flags",
]

WELL_FIELDS = [
    "record_id", "candidate_id", "district", "district_role", "boundary_status",
    "station_category", "station_count", "count_basis", "count_unit", "as_of_date",
    "station_id", "station_id_status", "crs", "crs_status", "source_id", "source_table",
    "source_page", "source_line", "source_note", "transformation_ids", "quality_flags",
]

SERIES_FIELDS = [
    "record_id", "series_id", "variable", "value", "unit", "district", "district_role",
    "boundary_status", "observation_date", "observation_interval", "timestamp_basis",
    "source_dataset", "source_record", "source_line", "data_status", "missing_reason",
    "transformation_ids", "quality_flags",
]

COVERAGE_FIELDS = [
    "district", "district_role", "boundary_status", "gw_seasons", "gw_records",
    "gw_depth_min_m_bgl", "gw_depth_max_m_bgl", "rainfall_months_available",
    "rainfall_months_missing", "rainfall_annual_total_mm", "rainfall_monthly_sum_mm",
    "dw_stations", "pz_stations", "total_stations", "hist_campaigns",
    "hist_first_campaign", "hist_last_campaign", "station_metadata_status",
    "crs_status", "boundary_geometry_status", "quality_flags",
]

SEASON_CODES = {"May 2023": "MAY23", "Aug 2023": "AUG23", "Nov 2023": "NOV23", "Jan 2024": "JAN24"}
CAMPAIGN = {
    "0": ("January", "01/02", "Jan-01", "Jan-31"),
    "1": ("pre-monsoon", "04/07", "Apr-01", "Jun-30"),
    "2": ("August", "08/09", "Aug-01", "Aug-31"),
    "3": ("post-monsoon", "10/13", "Oct-01", "Dec-31"),
}
MONTH_NAMES = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def role(district: str) -> str:
    return "core" if district in CORE_DISTRICTS else "envelope_context"


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    DATA.mkdir(parents=True, exist_ok=True)
    MANIFEST.mkdir(parents=True, exist_ok=True)

    gw_in = read_csv(ROOT / INPUTS["I02"]["path"])
    rain_in = read_csv(ROOT / INPUTS["I03"]["path"])
    well_in = read_csv(ROOT / INPUTS["I04"]["path"])
    hist_in = read_csv(ROOT / INPUTS["I06"]["path"])

    wells_by_district = {r["district"]: r for r in well_in if r["district"] in C1_DISTRICTS}
    gw_rows: list[dict[str, str]] = []
    for r in gw_in:
        if r["candidate_id"] != "C1" or r["district"] not in C1_DISTRICTS:
            continue
        district = r["district"]
        month = r["observation_month"]
        analysed = int(r["wells_analysed"])
        total = int(wells_by_district[district]["total_stations"])
        flags = ["NO_STATION_ID", "NO_GEOMETRY_NO_CRS", "FOUR_SEASONS_ONE_YEAR"]
        if analysed == 1:
            flags.append("SINGLE_WELL")
        if analysed > total:
            flags.append("ANALYSED_EXCEEDS_TABLE1_INVENTORY")
        bins = {k: r[k] for k in [
            "pct_0_2_mbgl", "pct_2_5_mbgl", "pct_5_10_mbgl", "pct_10_20_mbgl",
            "pct_20_30_mbgl", "pct_30_45_mbgl", "pct_gt_45_mbgl",
        ]}
        gw_rows.append({
            "record_id": f"W03-GW-{district.replace(' ', '')}-{month.replace('-', '')}",
            "candidate_id": "C1", "district": district, "district_role": role(district),
            "boundary_status": role(district), "source_dataset": "I02",
            "source_record": r["source_line"], "observation_date": month + "-01",
            "timestamp_basis": "month_start_proxy", "season_code": SEASON_CODES[r["season_label"]],
            "season_label": r["season_label"], "depth_unit": "m_bgl_positive_down",
            "depth_min_m_bgl": r["depth_min_mbgl"], "depth_max_m_bgl": r["depth_max_mbgl"],
            "depth_bins_pct_json": json.dumps(bins, separators=(",", ":")),
            "wells_analysed": str(analysed), "station_id": "",
            "station_id_status": "not_supplied_district_aggregate", "crs": "",
            "crs_status": "not_supplied_no_geometry", "source_id": r["source_id"],
            "source_table": r["source_table"], "source_page": r["source_page"],
            "source_line": r["source_line"], "transformation_ids": "T02;T03;T04;T05;T09;T10",
            "quality_flags": ";".join(flags),
        })
    write_csv(DATA / "AQS-W03-MF-groundwater-clean.v1.0.0.csv", GW_FIELDS, gw_rows)

    rain_rows: list[dict[str, str]] = []
    for r in rain_in:
        if r["candidate_id"] != "C1" or r["district"] not in C1_DISTRICTS:
            continue
        district = r["district"]
        missing = r["data_status"] != "Available"
        for index, name in enumerate(MONTH_NAMES, start=1):
            month = f"2023-{index:02d}"
            raw = "" if missing else r[name + "_mm"]
            rain_rows.append({
                "record_id": f"W03-RN-{district.replace(' ', '')}-{month.replace('-', '')}",
                "candidate_id": "C1", "district": district, "district_role": role(district),
                "boundary_status": role(district), "observation_date": month + "-01",
                "timestamp_basis": "month_start_proxy", "observation_month": month,
                "variable": "rainfall_monthly_mm", "value": raw, "unit": "mm",
                "data_status": "Missing" if missing else "Available",
                "missing_reason": "no_separate_row_in_cgwb_table_2" if missing else "",
                "season_group": "monsoon" if 6 <= index <= 9 else "non_monsoon",
                "station_id": "", "station_id_status": "not_supplied_district_aggregate",
                "crs": "", "crs_status": "not_supplied_no_geometry",
                "source_id": r["source_id"], "source_table": r["source_table"],
                "source_page": r["source_page"], "source_line": r["source_line"],
                "source_value_note": r["notes"],
                "transformation_ids": "T02;T03;T05;T06;T09;T10",
                "quality_flags": "NO_STATION_ID;NO_GEOMETRY_NO_CRS;ONE_YEAR_ONLY"
                + (";NO_SOURCE_ROW" if missing else ""),
            })
    write_csv(DATA / "AQS-W03-MF-rainfall-clean.v1.0.0.csv", RAIN_FIELDS, rain_rows)

    well_rows: list[dict[str, str]] = []
    for r in well_in:
        if r["candidate_id"] != "C1" or r["district"] not in C1_DISTRICTS:
            continue
        district = r["district"]
        for category, key in (("dug_well", "dug_wells"), ("piezometer", "piezometers")):
            inferred = (
                category == "piezometer"
                and r[key] == "0"
                and "blank" in r["notes"].lower()
                and r[key] == str(int(r["total_stations"]) - int(r["dug_wells"]))
            )
            flags = ["NO_STATION_ID", "NO_GEOMETRY_NO_CRS", "DISTRICT_COUNT_NOT_BLOCK_COUNT"]
            if inferred:
                flags.append("BLANK_PZ_CELL_TOTAL_EQUALS_DW")
            well_rows.append({
                "record_id": f"W03-WI-{district.replace(' ', '')}-{category}",
                "candidate_id": "C1", "district": district, "district_role": role(district),
                "boundary_status": role(district), "station_category": category,
                "station_count": r[key],
                "count_basis": "blank_cell_total_equals_dw_inferred_zero" if inferred else "printed_count",
                "count_unit": "stations", "as_of_date": "2023-03-31", "station_id": "",
                "station_id_status": "not_supplied_district_count", "crs": "",
                "crs_status": "not_supplied_no_geometry", "source_id": r["source_id"],
                "source_table": r["source_table"], "source_page": r["source_page"],
                "source_line": r["source_line"], "source_note": r["notes"],
                "transformation_ids": "T02;T03;T07;T09;T10", "quality_flags": ";".join(flags),
            })
    write_csv(DATA / "AQS-W03-MF-well-inventory-clean.v1.0.0.csv", WELL_FIELDS, well_rows)

    series_rows: list[dict[str, str]] = []
    for r in rain_rows:
        if r["data_status"] != "Available":
            continue
        series_rows.append({
            "record_id": r["record_id"].replace("W03-RN-", "W03-SR-RN-"),
            "series_id": "RAIN-2023", "variable": "rainfall_monthly_mm", "value": r["value"],
            "unit": "mm", "district": r["district"], "district_role": r["district_role"],
            "boundary_status": r["boundary_status"], "observation_date": r["observation_date"],
            "observation_interval": r["observation_month"],
            "timestamp_basis": "month_start_proxy", "source_dataset": "I03",
            "source_record": r["source_line"], "source_line": r["source_line"],
            "data_status": "Available", "missing_reason": "",
            "transformation_ids": "T05;T06;T11",
            "quality_flags": "ONE_YEAR_ONLY;DISTRICT_AGGREGATE_NOT_STATION",
        })

    for line_number, r in enumerate(hist_in, start=2):
        if r["district"] not in C1_DISTRICTS:
            continue
        label, interval, _start, _end = CAMPAIGN[r["season"]]
        locations = int(r["locations"])
        deep = int(r["locations_ge20"])
        share = round(100.0 * deep / locations, 2) if locations else ""
        base = f"W03-SR-HIST-{r['district'].replace(' ', '')}-{r['year']}-{r['season']}"
        for variable, value, unit in (
            ("gwl_sampling_locations_count", str(locations), "count"),
            ("gwl_deep_ge20_share_pct", str(share), "percent"),
        ):
            series_rows.append({
                "record_id": base + "-" + variable,
                "series_id": "HIST-CAMPAIGN-2004-2024", "variable": variable, "value": value,
                "unit": unit, "district": r["district"], "district_role": role(r["district"]),
                "boundary_status": role(r["district"]), "observation_date": "",
                "observation_interval": f"{r['year']}-{interval}",
                "timestamp_basis": f"campaign_month_window:{label}", "source_dataset": "I06",
                "source_record": str(line_number), "source_line": str(line_number),
                "data_status": "Available" if value != "" else "Missing",
                "missing_reason": "" if value != "" else "no_sampled_locations",
                "transformation_ids": "T08;T09;T11",
                "quality_flags": "DISTRICT_AGGREGATE_NOT_STATION;NO_EXACT_OBSERVATION_DATE;DERIVED_CAMPAIGN_SHARE;LOCATION_SET_CHANGES_OVER_TIME",
            })
    write_csv(DATA / "AQS-W03-MF-reference-series.v1.0.0.csv", SERIES_FIELDS, series_rows)

    coverage_rows: list[dict[str, str]] = []
    for district in C1_DISTRICTS:
        gw = [r for r in gw_rows if r["district"] == district]
        rain = [r for r in rain_rows if r["district"] == district]
        avail = [r for r in rain if r["data_status"] == "Available"]
        well = wells_by_district[district]
        hist = [r for r in hist_in if r["district"] == district]
        source_rain = next(r for r in rain_in if r["district"] == district)
        months_sum = "" if not avail else round(sum(float(source_rain[name + "_mm"]) for name in MONTH_NAMES), 2)
        flags = ["NO_STATION_METADATA", "NO_BOUNDARY_GEOMETRY", "DISTRICT_AGGREGATE_ONLY"]
        if len(avail) == 0:
            flags.append("NO_RAINFALL_SOURCE_ROW")
        if any("SINGLE_WELL" in r["quality_flags"] for r in gw):
            flags.append("SINGLE_WELL_SEASONS")
        coverage_rows.append({
            "district": district, "district_role": role(district), "boundary_status": role(district),
            "gw_seasons": str(len(gw)), "gw_records": str(len(gw)),
            "gw_depth_min_m_bgl": str(min(float(r["depth_min_m_bgl"]) for r in gw)),
            "gw_depth_max_m_bgl": str(max(float(r["depth_max_m_bgl"]) for r in gw)),
            "rainfall_months_available": str(len(avail)),
            "rainfall_months_missing": str(len(rain) - len(avail)),
            "rainfall_annual_total_mm": source_rain["annual_total_mm"],
            "rainfall_monthly_sum_mm": str(months_sum),
            "dw_stations": well["dug_wells"], "pz_stations": well["piezometers"],
            "total_stations": well["total_stations"], "hist_campaigns": str(len(hist)),
            "hist_first_campaign": min(r["year"] for r in hist),
            "hist_last_campaign": max(r["year"] for r in hist),
            "station_metadata_status": "not_supplied_no_station_id_or_coordinates",
            "crs_status": "not_supplied_no_geometry",
            "boundary_geometry_status": "not_supplied_provisional_district_names_only",
            "quality_flags": ";".join(flags),
        })
    write_csv(DATA / "AQS-W03-MF-coverage-summary.v1.0.0.csv", COVERAGE_FIELDS, coverage_rows)

    derived_specs = [
        ("AQS-W03-MF-groundwater-clean.v1.0.0.csv", len(gw_rows), "C1 district groundwater snapshots, normalized units/timestamps/flags"),
        ("AQS-W03-MF-rainfall-clean.v1.0.0.csv", len(rain_rows), "C1 district monthly rainfall 2023, long format with explicit missingness"),
        ("AQS-W03-MF-well-inventory-clean.v1.0.0.csv", len(well_rows), "C1 district station counts by category, as on 2023-03-31"),
        ("AQS-W03-MF-reference-series.v1.0.0.csv", len(series_rows), "Only supported series: 2023 monthly rainfall and 2004-2024 campaign counts/deep share"),
        ("AQS-W03-MF-coverage-summary.v1.0.0.csv", len(coverage_rows), "Per-district coverage, gaps and metadata status"),
    ]
    input_records = []
    for input_id, spec in INPUTS.items():
        path = ROOT / spec["path"]
        input_records.append({
            "input_id": input_id, "title": spec["title"], "path": spec["path"],
            "role": spec["role"], "sha256": sha256(path), "bytes": path.stat().st_size,
            "received_unchanged": True, "source_or_access": spec["source_url"],
            "notes": spec["notes"],
        })
    derived_records = []
    for name, rows, description in derived_specs:
        path = DATA / name
        derived_records.append({
            "path": f"deliverables/week-03/mf/data/{name}", "rows": rows,
            "sha256": sha256(path), "bytes": path.stat().st_size, "description": description,
        })

    manifest = {
        "manifest_schema": "AQS-W03-MF-cleaning-manifest/1.0.0",
        "manifest_id": "AQS-W03-MF-CLEANING-MANIFEST",
        "manifest_version": "1.0.0",
        "task_id": "AQS-W03-MF",
        "parent_task": "Clean reference records and hydrogeology note",
        "owner": "MF", "created": "2026-12-17", "status": "In Review",
        "sj_gate": "No-go/Defer for a measured C1 pilot (AQS-W03-SJ-feasibility-gate-2026-12-11.md)",
        "inputs": input_records,
        "derived_files": derived_records,
        "transformations": TRANSFORMATIONS,
        "units_and_crs": {
            "depth": "m bgl, positive down; no hydraulic-head conversion because datum/reference elevation is not supplied",
            "rainfall": "mm per calendar month",
            "station_counts": "count of stations, dimensionless",
            "deep_share": "percent of sampled locations with median depth >= 20 m bgl; derived from I06",
            "crs": "not applied: no station coordinates or boundary geometry in any received input",
            "unconfirmed_proposal": "W02 proposed EPSG:4326 for exchange and EPSG:32643 for analysis; recorded only as a proposal, not an applied transformation",
        },
        "timestamps": {
            "groundwater": "source YYYY-MM -> YYYY-MM-01 with month_start_proxy; source season_label retained",
            "rainfall": "calendar month 2023-01 to 2023-12 with month_start_proxy",
            "historical_campaigns": "campaign month window only; exact two-digit survey date not retained in I06",
            "well_inventory": "snapshot as on 2023-03-31",
        },
        "boundary_alignment": {
            "status": "provisional_not_frozen",
            "candidate": "C1",
            "core_districts": CORE_DISTRICTS,
            "envelope_context_districts": CONTEXT_DISTRICTS,
            "geometry_file": None,
            "geometry_crs": None,
            "block_assignability": "not supported: no block polygons or station-to-block mapping received",
            "source": "AQ-01-2026-12-03 conditional C1 decision and 2026-12-11 W03 No-go/Defer gate",
            "blocker": "B03-01 remains open; this package does not close C1-A or C1-D",
        },
        "reference_series_rule": {
            "included": [
                "rainfall_monthly_mm for 2023, four C1 districts with a source row",
                "gwl_sampling_locations_count and gwl_deep_ge20_share_pct for five C1 districts, 2004-2024 campaigns",
            ],
            "excluded": [
                "four seasonal 2023-24 depth snapshots are not a groundwater-level time series",
                "Shamli rainfall: no source row, therefore no synthetic series",
                "station-level head series: no station identifiers, coordinates or repeated station values received",
            ],
        },
        "claim_boundary": [
            "No approved pilot region or versioned boundary is established by this package.",
            "C1 remains a candidate for recovery work; SJ's No-go/Defer gate is not reversed here.",
            "C1-A and C1-D remain open; no station-level records or block geometry are supplied.",
            "District aggregates are not station or block values.",
            "m bgl depth is not hydraulic head and is not InSAR displacement.",
            "Four seasonal snapshots do not establish a groundwater-level trend.",
            "The historical series measures sampling locations and deep-share, not water-level change at a well.",
            "One year of monthly rainfall is seasonal context, not a climate trend.",
            "No deformation, validation, risk score, forecast or operational alert is produced.",
        ],
        "verification": {
            "expected_rows": {name: rows for name, rows, _ in derived_specs},
            "expected_districts": C1_DISTRICTS,
            "core_districts": CORE_DISTRICTS,
            "expected_variables": ["rainfall_monthly_mm", "gwl_sampling_locations_count", "gwl_deep_ge20_share_pct"],
        },
        "changelog": [
            {"version": "1.0.0", "date": "2026-12-17", "change": "First Week 3 cleaning package derived from unchanged Week 2 and historical-archive inputs."},
        ],
    }
    manifest_path = MANIFEST / "AQS-W03-MF-cleaning-manifest.v1.0.0.json"
    with manifest_path.open("w", encoding="utf-8", newline="") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)
        handle.write("\n")

    print("built W03 MF package")
    for name, rows, _ in derived_specs:
        print(f"  {name}: {rows} rows")
    print(f"  manifest: {manifest_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
