"""AquaInSAR W2 ingest and quality-check tools.

This package implements the AQS-DC v1.0.0 ingest contract. It validates CSV
structure, values, provenance and quality flags. It performs no science: no
matching, statistics, unit conversion, reprojection, interpolation or prediction.
Synthetic fixtures used in tests are labelled SYNTHETIC_TEST and are never
reported as AquaInSAR observations.
"""

__version__ = "1.0.0"
