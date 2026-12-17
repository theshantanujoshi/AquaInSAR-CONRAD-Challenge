"""Read-only C1 audit configuration and boundary selection."""
import json
import os
from pathlib import Path

os.environ["TMP"] = os.environ["TEMP"] = r"D:\temp"
os.environ["MPLCONFIGDIR"] = r"D:\AquaInSAR-work\matplotlib"
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
import sys
sys.dont_write_bytecode = True

from shapely.geometry import shape
from shapely import union_all

RAW = Path("D:/AquaInSAR-source-cache")
WORK = Path("D:/AquaInSAR-work")
OUT = WORK / "audit"
C1 = ("BAGHPAT", "MEERUT", "MUZAFFARNAGAR", "SAHARANPUR", "SHAMLI")


def polygons():
    data = json.loads((RAW / "boundaries/UTTAR_PRADESH_DISTRICTS.geojson").read_text(encoding="utf-8"))
    areas = {f["properties"]["dtname"].upper(): shape(f["geometry"]).buffer(0)
             for f in data["features"] if f["properties"]["dtname"].upper() in C1}
    if set(areas) != set(C1):
        raise ValueError(f"Unexpected C1 polygon inventory: {list(areas)}")
    return areas, union_all(list(areas.values()))


def save(name, data):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / name).write_text(json.dumps(data, indent=2, default=str, allow_nan=False), encoding="utf-8")
