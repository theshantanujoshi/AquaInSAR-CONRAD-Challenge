# AQS-W05-AC: Evaluation, Uncertainty and Error Modes

**Owner:** AC (Aishwary) · **Status:** Draft submitted - pending review

## Evaluation design

- Object: W4 groundwater-only seasonal district deep-share baseline; sample size **126**.
- Split: chronological: fit through 2021, holdout 2022-2024; plus 14-case forward pre-monsoon 2024; horizon: one CGWB survey campaign ahead.
- Labels: continuous district-campaign deep share only; no well-failure or risk-class labels.

## Performance (percentage points)

- Seasonal baseline: MAE 8.3178, RMSE 17.0203, bias -0.0943, p90 abs 26.6667.
- Carry-forward: MAE 8.4625, RMSE 18.7052.
- MAE bootstrap 95% CI: [5.8356, 11.154]; paired difference CI: [-1.2769, 0.9506].

## Error modes

- By district MAE: {"Baghpat": 13.8889, "Gautam Buddha Nagar": 10.8333, "Ghaziabad": 24.4444, "Hapur": 21.2963, "Hardoi": 0.0, "Jhansi": 2.7169, "Kanpur Dehat": 6.2593, "Lalitpur": 0.0, "Lucknow": 2.4338, "Meerut": 7.5066, "Muzaffarnagar": 6.5079, "Saharanpur": 0.0056, "Shamli": 20.5556, "Unnao": 0.0}.
- By campaign MAE: {"2022-August": 4.0272, "2022-January": 4.1502, "2022-Post-monsoon": 7.6498, "2022-Pre-monsoon": 5.4768, "2023-August": 13.0023, "2023-January": 8.1692, "2023-Post-monsoon": 9.3185, "2023-Pre-monsoon": 16.3244, "2024-January": 6.7417}.
- Small-sample slice (<=2 locations): {"n": 24, "mae_pp": 20.9722}.
- Extreme errors >20 pp: 15 cases retained in headline metrics; MAE excluding them (diagnostic only): 3.7773 pp.

## Exploratory threshold diagnostic (not a validated classifier)

- Seasonal baseline at >=50% deep share: {"threshold_pp": 50.0, "tp": 16, "fp": 5, "fn": 4, "tn": 101, "n": 126, "precision": 0.7619, "recall": 0.8, "false_positive_rate": 0.0472}.
- Carry-forward: {"threshold_pp": 50.0, "tp": 16, "fp": 6, "fn": 4, "tn": 100, "n": 126, "precision": 0.7273, "recall": 0.8, "false_positive_rate": 0.0566}.
- Warning lead time: NOT_ESTIMABLE: no well-failure event dates or event definitions exist.

## Uncertainty and verdict

- Bootstrap 95% CI of holdout MAE quantifies sampling variability on this fixed holdout, not prospective uncertainty.
- District and campaign MAE ranges show uneven coverage; some district-campaigns have 1-2 sampled locations.
- The 50% threshold is a post-hoc descriptive cut of a continuous deep-share estimate, not an approved alert rule.
- Telemetry sign convention and measurement datum remain provisional (reports/phase3_assumptions.md).

- Risk classification justified: False; forecasting justified: False; operational alert justified: False.
- Retained output: exploratory groundwater-only seasonal district baseline with uncertainty and coverage masks.
- Reason: No paired InSAR deformation data, no station-level ground reference, no failure labels and no independent displacement validation..
