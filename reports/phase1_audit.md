# Phase 1 audit and Gate 1

**Usable with caveats for diagnostic work. Fix first for regional vertical subsidence labels or cross-export groundwater fusion.** The area denominator is the five current district polygons, roughly 11,638 km², measured in EPSG:6933. Counts describe these cached snapshots.

| Dimension | Severity | Result |
|---|---|---|
| Groundwater completeness and freshness | High | The long UPGW telemetry export has 1,316,843 C1-labelled observations and 402 exact name/coordinate site keys from January 2021 to December 2025. The 2025 enriched export has 65,369 observations and 49 sites across four districts. The 2026 export has 89,223 and 91 through October 28 in all five. |
| Groundwater integrity and validity | High | In the long export, 58,434 rows lie outside the named district, of which 11,936 lie outside C1 entirely. There are 639 invalid or nonfinite readings and 10,628 magnitudes over 200 m. The older UPGW manual export has 136 conflicting duplicate timestamp keys and a 1,074 m value. Enriched 2026 includes −999 and 192 values whose absolute magnitude exceeds reported well depth. |
| Cross-export identity and datum | Critical for pooled labels | Exact and mutual 100 m matches between the long and either enriched UPGW export each return zero sites. Recent CGWB manual and telemetry share four station keys but no simultaneous samples. No observed paired measurements establish a sign or elevation conversion. |
| Gridded climate | Medium | 264 paired months per district with no missing paired month. POWER estimates are systematically wetter in this sample. |
| Gauge climate | High | Zero complete station-months among 2,084 observed station-months after screening. Station-based monthly bias and correlation are undefined. |
| Dual-frame coverage and reference | Critical for vertical target | Dual-frame geometry covers 72.20% of all C1. 1.09% passes the provisional joint quality screen. GNSS overlap does not establish a usable reference tie. |
| Static coverage | Medium | DEM tile footprint covers 95.59% of C1 and WorldCover 95.59% before internal nodata. Eastward gaps are concentrated in Meerut and Muzaffarnagar. |

## Groundwater reconciliation

All nine cached groundwater CSVs were streamed. Explicit CSV quotes and delimiter preserved quoted station names. No parser rejects were recorded on the scans. Groundwater timestamps parsed without timezone conversion. Site counts above use exact numeric coordinates. Duplicate and comparison keys round coordinates to four decimal places and normalize whitespace and case in names. The spatial test validates coordinate inclusion in labelled districts and C1, while retaining mismatches for inspection. Coordinate-only diagnostics use unique mutual matches within 100 m in the same district and agency and require exact timestamps for value comparison. The absence of a match under these rules does not prove wells are distinct.

Flags are diagnostics, with no physical conversion or automatic exclusion. The long UPGW export has 2,130 jumps above 5 m between observations exactly six hours apart and 133 runs of at least 29 identical six-hour readings. Unknown datum, freezing, measurement resets, changes in pumping and source sentinels need different treatments. The enriched 2025 export has no Baghpat rows. CGWB's recent manual observations in the C1 subset stop in January 2023. All ranges and issue counts by export are in the [groundwater profile](/D:/AquaInSAR-work/audit/groundwater.json) and [overlap audit](/D:/AquaInSAR-work/audit/groundwater_overlap.json).

## Climate reconciliation

The comparison uses common district-calendar-month pairs from January 2004 to December 2025. Multiply POWER's daily rate by the actual number of days and require full IMD valid-day counts. Each series represents its source's sampled grid point, which can differ geographically.

| District | Paired months | POWER minus IMD, mm/month | Pearson r |
|---|---:|---:|---:|
| Baghpat | 264 | +20.39 | 0.897 |
| Meerut | 264 | +8.69 | 0.883 |
| Muzaffarnagar | 264 | +7.15 | 0.871 |
| Saharanpur | 264 | +33.80 | 0.897 |
| Shamli | 264 | +37.12 | 0.860 |

The CWC daily files had 872 and 388 observed gauge months, and the UPGW hourly files had 706 and 118. Require one valid reading per expected interval for a complete gauge month. No month met that rule. Missing intervals were not filled with zero. The scanned gauge files also contain negative readings and extreme totals above 500 mm per interval, with no Meerut rows in the daily CWC files or Saharanpur rows in the hourly UPGW files. [Climate audit](/D:/AquaInSAR-work/audit/climate.json)

## Footprints and reference

Frame polygons define geometric support. For valid-pixel areas, intersect native pixel polygons with frame and district polygons, then compute areas in EPSG:6933. Both-frame percentages use the geometric intersection of the resulting masks. The provisional quality mask requires finite LOS and plausible unit vectors, plus both 12- and 24-day nonzero coherence bytes at least 77. This represents 0.30 only if scaling is byte/255. The native files do not declare that scale. LOS has no declared nodata value, so the LOS finite test alone is weak.

| Area | 027A geometric % | 136D geometric % | Both geometries % | Both pass quality % |
|---|---:|---:|---:|---:|
| C1 | 73.82 | 92.53 | 72.20 | 1.09 |
| Baghpat | 50.79 | 100.00 | 50.79 | 0.70 |
| Meerut | 7.94 | 73.00 | 7.20 | 0.02 |
| Muzaffarnagar | 99.68 | 93.81 | 93.49 | 1.29 |
| Saharanpur | 100.00 | 100.00 | 100.00 | 1.89 |
| Shamli | 100.00 | 100.00 | 100.00 | 0.91 |

Individually, 027A covers 73.12% of C1 with both coherence products present before thresholds and 1.40% after the full provisional screen. The figures for 136D are 92.53% and 3.21%. Meerut has 14.28% east of 78°E and Muzaffarnagar 5.20%. Saharanpur has zero eastern loss. GLO-30 covers 85.70% and 94.79% of Meerut and Muzaffarnagar, respectively. WorldCover covers 85.72% and 94.80%. The small GLO-30 difference reflects tile bounds. [Spatial evidence](/D:/AquaInSAR-work/audit/spatial.json)

Frame indexes list 223 epochs from 2014-10-31 to 2024-07-10 for 027A, and 233 from 2014-10-15 to 2024-10-22 for 136D. Diagnostic OLS fits to the Up component in their common **index** interval show why ties are premature. No velocity epoch or step/seasonality model has been verified.

| GNSS site | Common-window solutions | span in days | Raw Up slope, mm/year |
|---|---:|---:|---:|
| DELH | 7 | 6 | +607.89 |
| DRDN | 32 | 31 | −5.89 |
| MAT4 | 7 | 6 | −69.65 |
| IITK | 781 | 896 | +1.37 |

IGS20 and IN copies have identical Up diagnostics for these sites. Very short arcs yield unstable annualized slopes. These figures assess overlap and suitability and are not calibration coefficients.

## Review and reproducibility

The independent analysis-reviewer returned **SHIP WITH CAVEATS** for this diagnostic audit and **FIX FIRST** for regional subsidence modeling or fused groundwater labels. It reproduced 1,316,843 UPGW observations independently, checked the five rainfall metrics and independently estimated 1.09264% joint quality area versus 1.09149% (0.00115 percentage-point gap from different pixel alignment and area methods). Its SQL review found no fan-out in the audit comparisons. Its additional checks identified sparse gauge coverage and the unresolved reference levels.

From the repository root with the D: audit environment:

```powershell
$env:TMP='D:\temp'
$env:TEMP=$env:TMP
$env:PIP_CACHE_DIR='D:\cache\pip'
$py='D:\AquaInSAR-work\venv\Scripts\python.exe'
& $py -B src/audit/inventory.py
& $py -B src/audit/tables.py groundwater
& $py -B src/audit/tables.py climate
& $py -B src/audit/spatial.py
& $py -B src/audit/figures.py
```

[Coverage, rainfall and groundwater figures](/D:/AquaInSAR-work/figures) · [Data context](../DATA_CONTEXT.md)

Gate 1 stops before feature construction. The recommended first target is **next-month within-well drawdown**, in metres positive down relative to the prior reliable month. Use UPGW telemetry screened per well and resolve the source sign first. Keep station networks separate until identity and datum are confirmed. Evaluate forward in time and on unseen stations. C1-wide vertical subsidence should wait for compatible velocity metadata, more reliable dual-track coverage and a reference check. An earlier radar task could be restricted to the verified coherent overlap and explicitly scoped as a separate target.
