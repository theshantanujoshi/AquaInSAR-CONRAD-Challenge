# AQS-W03-AC: Exploratory Joined-Data Workflow

**Owner:** AC (Aishwary) · **Package:** `software/AC_W3_W6` v1.0.0 · **Status:** Draft submitted - pending review

## Spatial and temporal matching rules

- Spatial: `exact district name; no boundary geometry or station coordinates available`.
- Temporal: `exact campaign date for reference series; +/-15 days for deformation`.
- Source IDs are preserved on every row (`mf_record_id_share`, `mf_record_id_count`, `rain_record_id`, `history_district/year/season`, `deformation_observation_id`).

## Coverage before interpretation

- Campaign rows: **362**, period 2004-01-01 to 2024-05-01, districts: Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli.
- MF reference series matched campaigns: 362 (unmatched 0).
- Historical model campaigns matched: 362 (unmatched 0).
- Rainfall: 16 campaign matches; Only 2023 monthly rainfall; Shamli absent; no historical rainfall series in repo.
- Deformation: **NOT_AVAILABLE** (rows read: 0, matched: 0).
- MF/history deep-share agreement: 362 paired campaigns, max abs diff 0.0046 pp, count >1 pp: 0.

## Outputs

- `data/w3_joined_reference.csv` — joined rows with source IDs and join notes.
- `data/w3_join_coverage.json` — full coverage, missingness and agreement statistics.
- `plots/w3_historical_deep_share.svg` — descriptive district trajectories.
- `plots/w3_rainfall_vs_deep_share_2023.svg` — exploratory 2023 rainfall vs seasonal deep share.

## Claim boundary

Exploratory ground-reference join only. No deformation observations, groundwater-stress association, validation or risk prediction is claimed.
