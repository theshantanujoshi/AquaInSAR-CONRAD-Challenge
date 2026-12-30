"""Shared IO, hashing, campaign keys and dependency-free SVG plots."""

from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable

PACKAGE_ROOT = Path(__file__).resolve().parents[2]
ROOT = PACKAGE_ROOT.parents[1]

MF_REFERENCE = ROOT / "deliverables/week-03/mf/data/AQS-W03-MF-reference-series.v1.0.0.csv"
MF_GROUNDWATER = ROOT / "deliverables/week-03/mf/data/AQS-W03-MF-groundwater-clean.v1.0.0.csv"
MF_RAINFALL = ROOT / "deliverables/week-03/mf/data/AQS-W03-MF-rainfall-clean.v1.0.0.csv"
HISTORY = ROOT / "software/historical_model/history.csv"
HISTORY_EVALUATION = ROOT / "software/historical_model/evaluation.json"
W2_CONTRACT = ROOT / "software/AquaInSAR_W2/contracts/AquaInSAR_Data_Contract_v1.0.0.json"

SEASONS = ("January", "Pre-monsoon", "August", "Post-monsoon")
# Month windows used by MF W03 transformation T08 and historical_model campaign codes.
CAMPAIGN_WINDOWS = {0: "01/02", 1: "04/07", 2: "08/09", 3: "10/13"}
WINDOW_TO_SEASON = {window: season for season, window in CAMPAIGN_WINDOWS.items()}
CORE_DISTRICTS = ("Baghpat", "Shamli", "Muzaffarnagar")
C1_DISTRICTS = CORE_DISTRICTS + ("Meerut", "Saharanpur")


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def write_csv(path: Path, rows: list[dict[str, Any]], fieldnames: list[str] | None = None) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    names = fieldnames or (list(rows[0]) if rows else [])
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=names, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def parse_campaign_date(text: str) -> tuple[int, int] | None:
    """Parse an MF campaign interval like '2023-04/07' into (year, season code)."""
    if not text or "-" not in text:
        return None
    year_text, window = text.split("-", 1)
    if not year_text.isdigit() or window not in WINDOW_TO_SEASON:
        return None
    return int(year_text), WINDOW_TO_SEASON[window]


def campaign_time(year: int, season: int) -> int:
    return 4 * year + season


def campaign_label(year: int, season: int) -> str:
    return f"{year}-{SEASONS[season]}"


def campaign_date_iso(year: int, season: int) -> str:
    months = {0: "01", 1: "05", 2: "08", 3: "11"}
    return f"{year}-{months[season]}-01"


def svg_line_plot(
    path: Path,
    title: str,
    series: dict[str, list[tuple[float, float]]],
    x_label: str,
    y_label: str,
    width: int = 720,
    height: int = 360,
) -> None:
    """Write a small readable line plot using only the standard library."""
    all_points = [point for points in series.values() for point in points]
    if not all_points:
        raise ValueError("cannot plot empty series")
    x_min = min(x for x, _ in all_points)
    x_max = max(x for x, _ in all_points)
    y_min = min(y for _, y in all_points)
    y_max = max(y for _, y in all_points)
    if x_max == x_min:
        x_max = x_min + 1
    if y_max == y_min:
        y_min = max(0.0, y_min - 1)
        y_max = y_max + 1
    left, right, top, bottom = 70, width - 25, 55, height - 55
    scale_x = lambda x: left + (x - x_min) / (x_max - x_min) * (right - left)
    scale_y = lambda y: bottom - (y - y_min) / (y_max - y_min) * (bottom - top)
    palette = ("#1f77b4", "#d62728", "#2ca02c", "#ff7f0e", "#9467bd", "#8c564b")
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="28" font-size="15" font-family="sans-serif">{_escape(title)}</text>',
        f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#333"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#333"/>',
        f'<text x="{left}" y="{height-18}" font-size="11" font-family="sans-serif">{_escape(x_label)}</text>',
        f'<text x="12" y="{top}" font-size="11" font-family="sans-serif">{_escape(y_label)}</text>',
        f'<text x="{left}" y="{bottom+16}" font-size="10" font-family="sans-serif">{x_min:g}</text>',
        f'<text x="{right-32}" y="{bottom+16}" font-size="10" font-family="sans-serif">{x_max:g}</text>',
        f'<text x="18" y="{bottom}" font-size="10" font-family="sans-serif">{y_min:g}</text>',
        f'<text x="18" y="{top+10}" font-size="10" font-family="sans-serif">{y_max:g}</text>',
    ]
    for index, (name, points) in enumerate(series.items()):
        color = palette[index % len(palette)]
        ordered = sorted(points)
        poly = " ".join(f"{scale_x(x):.1f},{scale_y(y):.1f}" for x, y in ordered)
        parts.append(
            f'<polyline fill="none" stroke="{color}" stroke-width="2" points="{poly}"/>'
        )
        legend_y = top + 16 * index
        parts.append(
            f'<rect x="{right-150}" y="{legend_y-9}" width="10" height="10" fill="{color}"/>'
            f'<text x="{right-136}" y="{legend_y}" font-size="10" font-family="sans-serif">{_escape(name)}</text>'
        )
    parts.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def _escape(text: str) -> str:
    return (
        text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def percentile(sorted_values: list[float], fraction: float) -> float:
    if not sorted_values:
        raise ValueError("empty sample")
    if len(sorted_values) == 1:
        return sorted_values[0]
    position = fraction * (len(sorted_values) - 1)
    lower = int(position)
    upper = min(lower + 1, len(sorted_values) - 1)
    weight = position - lower
    return sorted_values[lower] * (1 - weight) + sorted_values[upper] * weight
