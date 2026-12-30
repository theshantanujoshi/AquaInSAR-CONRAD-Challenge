# AQS-W04-AC: Simple Baseline and Model/No-Model Decision

**Owner:** AC (Aishwary) · **Status:** Draft submitted - pending review

## Baseline definition

- Target: share of sampled monitoring locations with groundwater >=20 m bgl, next district-campaign, in percentage points.
- Frozen pooled weights: `{"previous_campaign": 0.5, "previous_year": 0.3, "season_adjusted_previous": 0.2, "recent_season_median": 0.0}` (fit through 2021 using `software/historical_model/train.py`, imported unmodified).
- Split sizes: {"fit_through_2021": 823, "chronological_holdout_2022_2024": 126, "forward_premonsoon_2024": 14}.

## Chronological holdout results (2022-2024)

- Seasonal baseline MAE: **8.3178 pp** (95% bootstrap CI [5.8356, 11.154]), RMSE 17.0203, bias -0.0943 pp.
- Carry-forward MAE: **8.4625 pp**.
- Paired absolute-error difference 95% CI: [-1.2769, 0.9506] pp.
- Forward pre-monsoon 2024: seasonal 10.158 pp, carry-forward 13.0164 pp.
- Cross-check with `evaluation.json`: {"published_holdout_mae_pp": {"previous": 8.4625, "yearAgo": 10.1488, "estimate": 8.3178}, "reproduced_holdout_mae_pp": {"carry_forward": 8.4625, "seasonal_estimate": 8.3178}}.

## Sensitivity and uncertainty

- By district MAE (pp): {"Baghpat": 13.8889, "Gautam Buddha Nagar": 10.8333, "Ghaziabad": 24.4444, "Hapur": 21.2963, "Hardoi": 0.0, "Jhansi": 2.7169, "Kanpur Dehat": 6.2593, "Lalitpur": 0.0, "Lucknow": 2.4338, "Meerut": 7.5066, "Muzaffarnagar": 6.5079, "Saharanpur": 0.0056, "Shamli": 20.5556, "Unnao": 0.0}.
- Sample-size slices: {"locations_le_2": {"n": 24, "mae_pp": 20.9722}, "locations_gt_2": {"n": 102, "mae_pp": 5.3402}}.

## Decision

- Satellite risk classification: **NO-MODEL**.
- Groundwater-only seasonal baseline: **RETAIN_AS_EXPLORATORY_BENCHMARK**.
- Claim level: Observed/Associated for district-campaign retrospective benchmark only; not Validated or Predicted for operational use..
- Reasons:
  - No paired Sentinel-1/InSAR deformation observations exist in the repository.
  - Phase 1 audit reports only 1.09% of C1 passing the provisional dual-frame quality screen and no well crosswalk.
  - No station-level well metadata, versioned boundary or validation labels exist (C1-A, C1-D open; Dec 16 gate No-go/Defer).
  - No well-failure events, warning lead-time labels or operational outcome definitions exist.

