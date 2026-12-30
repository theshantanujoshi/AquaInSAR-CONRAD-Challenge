"""W3: auditable exploratory join of reference series and optional displacement.

Spatial matching is exact district name until a versioned C1 boundary and station
coordinates exist. Temporal matching uses exact campaign date keys for reference
series and a pre-registered +/-window_days rule for optional deformation inputs.
Source record IDs are preserved on every joined row. No association or risk score
is computed; coverage and missingness are reported before interpretation.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from .common import (
    CAMPAIGN_WINDOWS,
    C1_DISTRICTS,
    CORE_DISTRICTS,
    HISTORY,
    MF_REFERENCE,
    PACKAGE_ROOT,
    campaign_date_iso,
    campaign_label,
    campaign_time,
    parse_campaign_date,
    percentile,
    read_csv,
    svg_line_plot,
    write_csv,
    write_json,
)

JOIN_FIELDS = [
    "join_id", "district", "district_role", "year", "season_code", "season",
    "campaign_date", "mf_share_pct", "mf_locations", "mf_record_id_share",
    "mf_record_id_count", "history_share_pct", "history_locations",
    "history_measurements", "share_difference_pp", "rainfall_month",
    "rainfall_monthly_mm", "rain_record_id", "deformation_observation_id",
    "deformation_value", "deformation_unit", "deformation_quality_flag",
    "deformation_status", "join_notes",
]


def _load_reference_series(path: Path) -> tuple[dict, dict, dict, dict[str, int]]:
    share, count, rain = {}, {}, {}
    out_of_scope = Counter()
    for row in read_csv(path):
        district = row["district"]
        if district not in C1_DISTRICTS:
            out_of_scope[district] += 1
            continue
        variable = row["variable"]
        campaign_text = row["observation_date"] or row["observation_interval"]
        if variable == "gwl_deep_ge20_share_pct":
            parsed = parse_campaign_date(campaign_text)
            if parsed is None:
                raise ValueError(f"unparseable campaign date: {campaign_text}")
            share[(district, *parsed)] = (float(row["value"]), row["record_id"], row["series_id"])
        elif variable == "gwl_sampling_locations_count":
            parsed = parse_campaign_date(campaign_text)
            if parsed is None:
                raise ValueError(f"unparseable campaign date: {campaign_text}")
            count[(district, *parsed)] = (int(row["value"]), row["record_id"])
        elif variable == "rainfall_monthly_mm":
            rain[(district, row["observation_interval"])] = (float(row["value"]), row["record_id"])
    return share, count, rain, dict(out_of_scope)


def _load_history(path: Path) -> tuple[dict, dict[str, int]]:
    series, out_of_scope = {}, Counter()
    for row in read_csv(path):
        district = row["district"]
        if district not in C1_DISTRICTS:
            out_of_scope[district] += 1
            continue
        year, season = int(row["year"]), int(row["season"])
        locations = int(row["locations"])
        if locations <= 0:
            raise ValueError(f"invalid location count: {row}")
        series[(district, year, season)] = {
            "share_pct": 100.0 * int(row["locations_ge20"]) / locations,
            "locations": locations,
            "measurements": int(row["measurements"]),
        }
    return series, dict(out_of_scope)


def _load_deformation(path: Path, strict: bool = True) -> list[dict[str, str]]:
    """Load an AQS-DC v1.0.0 displacement CSV, optionally via the W2 validator."""
    if strict:
        import importlib.util
        import sys

        w2_src = PACKAGE_ROOT.parent / "AquaInSAR_W2" / "src"
        if str(w2_src) not in sys.path:
            sys.path.insert(0, str(w2_src))
        from aquainsar_w2.ingest import load_contract, validate_csv  # type: ignore

        contract = load_contract(
            PACKAGE_ROOT.parent / "AquaInSAR_W2/contracts/AquaInSAR_Data_Contract_v1.0.0.json"
        )
        report = validate_csv(path, "AQS-INSAR-S1-DISPLACEMENT", contract)
        if report.status == "FAIL":
            raise ValueError(f"deformation CSV failed W2 ingest checks: {report.error_count} errors")
    return read_csv(path)


def build_join(
    deformation_csv: Path | None = None,
    window_days: int = 15,
    strict_deformation: bool = True,
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    """Build the joined dataset and a coverage/missingness report."""
    if window_days < 0:
        raise ValueError("window_days must be non-negative")
    mf_share, mf_count, rain, mf_excluded = _load_reference_series(MF_REFERENCE)
    history, hist_excluded = _load_history(HISTORY)
    deformation = _load_deformation(deformation_csv, strict_deformation) if deformation_csv else []
    by_district_date: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in deformation:
        key = (row.get("district", ""), row.get("acquisition_date", ""))
        by_district_date[key].append(row)

    keys = sorted(set(mf_share) | set(history), key=lambda k: (k[0], k[1], k[2]))
    rows: list[dict[str, Any]] = []
    unmatched_mf = 0
    unmatched_history = 0
    matched_deformation = 0
    rain_matched = 0

    for district, year, season in keys:
        key = (district, year, season)
        mf_s = mf_share.get(key)
        mf_c = mf_count.get(key)
        hist = history.get(key)
        if mf_s is None or mf_c is None:
            unmatched_mf += 1
        if hist is None:
            unmatched_history += 1
        campaign_date = campaign_date_iso(year, season)
        rain_month = f"{year}-{campaign_date[5:7]}"
        rain_entry = rain.get((district, rain_month))
        if rain_entry:
            rain_matched += 1

        notes: list[str] = []
        if mf_s is None:
            notes.append("MF_SHARE_MISSING")
        if hist is None:
            notes.append("HISTORY_MISSING")
        if rain_entry is None:
            notes.append("RAIN_UNAVAILABLE")

        deformation_row = None
        if deformation:
            target_date = date.fromisoformat(campaign_date)
            candidates = []
            for offset in range(-window_days, window_days + 1):
                candidates.extend(by_district_date.get((district, (target_date + timedelta(days=offset)).isoformat()), []))
            if candidates:
                deformation_row = min(
                    candidates,
                    key=lambda r: abs((date.fromisoformat(r["acquisition_date"]) - target_date).days),
                )
                matched_deformation += 1
            else:
                notes.append("DEFORMATION_NO_MATCH_IN_WINDOW")

        diff = None
        if mf_s and hist:
            diff = round(mf_s[0] - hist["share_pct"], 4)
            if abs(diff) > 1.0:
                notes.append("MF_HISTORY_SHARE_DIFF_GT_1PP")

        rows.append({
            "join_id": f"{district}-{year}-S{season}",
            "district": district,
            "district_role": "core" if district in CORE_DISTRICTS else "envelope_context",
            "year": year,
            "season_code": season,
            "season": campaign_label(year, season),
            "campaign_date": campaign_date,
            "mf_share_pct": mf_s[0] if mf_s else "",
            "mf_locations": mf_c[0] if mf_c else "",
            "mf_record_id_share": mf_s[1] if mf_s else "",
            "mf_record_id_count": mf_c[1] if mf_c else "",
            "history_share_pct": round(hist["share_pct"], 4) if hist else "",
            "history_locations": hist["locations"] if hist else "",
            "history_measurements": hist["measurements"] if hist else "",
            "share_difference_pp": diff if diff is not None else "",
            "rainfall_month": rain_month,
            "rainfall_monthly_mm": rain_entry[0] if rain_entry else "",
            "rain_record_id": rain_entry[1] if rain_entry else "",
            "deformation_observation_id": deformation_row["observation_id"] if deformation_row else "",
            "deformation_value": deformation_row["deformation_value"] if deformation_row else "",
            "deformation_unit": deformation_row["deformation_unit"] if deformation_row else "",
            "deformation_quality_flag": deformation_row["quality_flag"] if deformation_row else "",
            "deformation_status": "MATCHED" if deformation_row else ("NOT_AVAILABLE" if not deformation else "UNMATCHED"),
            "join_notes": ";".join(notes),
        })

    paired = [abs(r["share_difference_pp"]) for r in rows if r["share_difference_pp"] != ""]
    miss = {field: sum(1 for r in rows if r[field] == "") for field in JOIN_FIELDS}
    coverage = {
        "spatial_rule": "exact district name; no boundary geometry or station coordinates available",
        "temporal_rule": "exact campaign date for reference series; +/-%d days for deformation" % window_days,
        "districts": sorted({r["district"] for r in rows}),
        "core_districts": list(CORE_DISTRICTS),
        "campaign_rows": len(rows),
        "date_range": [min(r["campaign_date"] for r in rows), max(r["campaign_date"] for r in rows)],
        "sources": {
            "mf_reference_series": {"rows_read": len(read_csv(MF_REFERENCE)), "out_of_scope": mf_excluded,
                                    "matched_campaigns": len(mf_share), "unmatched_campaigns": unmatched_mf},
            "historical_model_history": {"rows_read": len(read_csv(HISTORY)), "out_of_scope": hist_excluded,
                                         "matched_campaigns": len(history), "unmatched_campaigns": unmatched_history},
            "mf_rainfall_2023": {"months_available": len(rain), "campaign_matches": rain_matched,
                                 "note": "Only 2023 monthly rainfall; Shamli absent; no historical rainfall series in repo"},
            "deformation": {"input_path": str(deformation_csv) if deformation_csv else None,
                            "rows_read": len(deformation), "matched": matched_deformation,
                            "status": "NOT_AVAILABLE" if not deformation else "PROVIDED"},
        },
        "mf_vs_history_share_agreement": {
            "paired_campaigns": len(paired),
            "max_abs_diff_pp": max(paired) if paired else None,
            "p95_abs_diff_pp": round(percentile(sorted(paired), 0.95), 4) if paired else None,
            "count_gt_1pp": sum(1 for p in paired if p > 1.0),
        },
        "missingness": miss,
        "claim_boundary": "Exploratory ground-reference join only. No deformation observations, "
                          "groundwater-stress association, validation or risk prediction is claimed.",
    }
    return rows, coverage


def _svg_scatter(path: Path, points: dict[str, list[tuple[float, float]]], title: str,
                 x_label: str, y_label: str) -> None:
    all_points = [p for pts in points.values() for p in pts]
    if not all_points:
        return
    width, height = 720, 360
    left, right, top, bottom = 70, width - 25, 55, height - 55
    xs = [x for x, _ in all_points]
    ys = [y for _, y in all_points]
    x_min, x_max = min(xs), max(xs)
    y_min, y_max = min(ys), max(ys)
    x_max = x_max + 1 if x_max == x_min else x_max
    y_max = y_max + 1 if y_max == y_min else y_max
    scale_x = lambda x: left + (x - x_min) / (x_max - x_min) * (right - left)
    scale_y = lambda y: bottom - (y - y_min) / (y_max - y_min) * (bottom - top)
    palette = ("#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#9467bd")
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="28" font-size="15" font-family="sans-serif">{title}</text>',
        f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#333"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#333"/>',
        f'<text x="{left}" y="{height-18}" font-size="11" font-family="sans-serif">{x_label}</text>',
        f'<text x="12" y="{top}" font-size="11" font-family="sans-serif">{y_label}</text>',
    ]
    for index, (name, pts) in enumerate(points.items()):
        color = palette[index % len(palette)]
        for x, y in sorted(pts):
            parts.append(
                f'<circle cx="{scale_x(x):.1f}" cy="{scale_y(y):.1f}" r="4" '
                f'fill="{color}" fill-opacity="0.8"/>'
            )
        parts.append(
            f'<rect x="{right-150}" y="{top+16*index-9}" width="10" height="10" fill="{color}"/>'
            f'<text x="{right-136}" y="{top+16*index}" font-size="10" font-family="sans-serif">{name}</text>'
        )
    parts.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def write_w3_outputs(rows: list[dict[str, Any]], coverage: dict[str, Any]) -> dict[str, str]:
    data_dir = PACKAGE_ROOT / "data"
    plots_dir = PACKAGE_ROOT / "plots"
    joined_path = data_dir / "w3_joined_reference.csv"
    coverage_path = data_dir / "w3_join_coverage.json"
    write_csv(joined_path, rows, JOIN_FIELDS)
    write_json(coverage_path, coverage)

    by_district: dict[str, list[tuple[float, float]]] = defaultdict(list)
    rain_points: dict[str, list[tuple[float, float]]] = defaultdict(list)
    for row in rows:
        if row["history_share_pct"] != "":
            by_district[row["district"]].append((row["year"] + row["season_code"] / 4,
                                                 float(row["history_share_pct"])))
        if row["rainfall_monthly_mm"] != "" and row["mf_share_pct"] != "":
            rain_points[row["district"]].append((float(row["rainfall_monthly_mm"]),
                                                 float(row["mf_share_pct"])))
    line_path = plots_dir / "w3_historical_deep_share.svg"
    scatter_path = plots_dir / "w3_rainfall_vs_deep_share_2023.svg"
    svg_line_plot(
        line_path,
        "C1 district deep-water share (>=20 m bgl), 2004-2024",
        dict(by_district),
        "Year (fractional by campaign)",
        "Share of sampled locations (%)",
    )
    scatter_n = sum(len(points) for points in rain_points.values())
    _svg_scatter(
        scatter_path,
        dict(rain_points),
        f"2023 monthly rainfall vs seasonal deep share (exploratory, n={scatter_n})",
        "Monthly rainfall (mm)",
        "Groundwater >=20 m bgl (%)",
    )
    return {
        "joined_csv": str(joined_path.relative_to(PACKAGE_ROOT)),
        "coverage_json": str(coverage_path.relative_to(PACKAGE_ROOT)),
        "line_plot": str(line_path.relative_to(PACKAGE_ROOT)),
        "scatter_plot": str(scatter_path.relative_to(PACKAGE_ROOT)),
    }
