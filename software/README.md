# Software

The packages use Python 3.10+ and the standard library; CI uses Python 3.12.
Run commands from the repository root. No package installation is required.

- [AC W3–W6 analytics](AC_W3_W6/README.md): exploratory joins, groundwater-only
  seasonal baseline, evaluation/uncertainty and frozen output layer with NO-MODEL
  decision for satellite risk classification.
- [W2 ingest and quality checks](AquaInSAR_W2/README.md): current W2 contract,
  CSV validation, batch JSON reports, and synthetic demonstration.
- [W1 contract tools](AquaInSAR_W1/README.md): earlier contract and comparison
  protocol, retained for reproducibility.

Run all repository checks with `python scripts/check_project.py`.
Package-specific CLI commands are documented in each README. These tools do not
process radar imagery or establish scientific validity.

AC owns contract/ingest software. SJ now owns the missing geospatial inputs.
See [team ownership](../docs/team-and-ownership.md).
