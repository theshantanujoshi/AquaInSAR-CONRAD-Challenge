"""Read-only CSV ingest/quality checks for the AquaInSAR W2 data contract.

The tool consumes AQS-DC v1.0.0 and produces structured JSON reports. It never
edits, filters, imputes or repairs input data. Passing validation means
structural consistency with the contract, not scientific validity.

Commands::

    python -m aquainsar_w2.ingest check-contract --contract PATH
    python -m aquainsar_w2.ingest check-csv --contract PATH --dataset ID --csv PATH
    python -m aquainsar_w2.ingest run-checks --contract PATH --config PATH \
        --output PATH [--run-id ID] [--operator NAME] [--redact-prefix DIR]
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import logging
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import date, datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Iterable

from . import __version__ as TOOL_VERSION

__all__ = [
    "ContractError",
    "Issue",
    "FileReport",
    "BatchReport",
    "load_contract",
    "validate_contract_structure",
    "validate_csv",
    "run_checks",
]

LOGGER = logging.getLogger("aquainsar_w2.ingest")

_SUPPORTED_TYPES = {"string", "date", "datetime", "decimal", "integer"}
_DATE_FIELDS = {
    "observation_date",
    "acquisition_date",
    "reference_date",
    "period_start",
    "period_end",
    "retrieval_date",
}
_UNIT_FIELD_TO_KEY = {
    "deformation_unit": "deformation",
    "measurement_unit": "groundwater_depth",
    "rainfall_unit": "rainfall",
}
_DATETIME_OFFSET_RE = re.compile(r"(Z|[+-]\d{2}:\d{2})$")


class ContractError(ValueError):
    """Raised when the contract or a run configuration cannot be used."""


@dataclass(frozen=True)
class Issue:
    severity: str
    rule_id: str
    dataset_id: str
    row: int | None
    field: str | None
    message: str


@dataclass
class FileReport:
    dataset_id: str
    path: str
    sha256: str
    rows_read: int = 0
    issues: list[Issue] = field(default_factory=list)
    status: str = "PASS"

    @property
    def error_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "ERROR")

    @property
    def warning_count(self) -> int:
        return sum(1 for i in self.issues if i.severity == "WARNING")

    def finalise(self) -> "FileReport":
        if self.error_count:
            self.status = "FAIL"
        elif self.warning_count:
            self.status = "PASS_WITH_WARNINGS"
        else:
            self.status = "PASS"
        return self

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["issues"] = [asdict(issue) for issue in self.issues]
        data["error_count"] = self.error_count
        data["warning_count"] = self.warning_count
        data["issue_count"] = len(self.issues)
        return data


@dataclass
class BatchReport:
    run_id: str
    run_timestamp_utc: str
    contract_id: str
    contract_version: str
    tool_version: str
    operator: str
    config_sha256: str
    synthetic: bool
    inputs: list[FileReport] = field(default_factory=list)
    status: str = "PASS"

    @property
    def report_schema_version(self) -> str:
        return "1.0"

    def finalise(self) -> "BatchReport":
        statuses = {item.status for item in self.inputs}
        if "FAIL" in statuses:
            self.status = "FAIL"
        elif "PASS_WITH_WARNINGS" in statuses:
            self.status = "PASS_WITH_WARNINGS"
        else:
            self.status = "PASS"
        return self

    def to_dict(self) -> dict[str, Any]:
        return {
            "report_schema_version": self.report_schema_version,
            "run_id": self.run_id,
            "run_timestamp_utc": self.run_timestamp_utc,
            "contract_id": self.contract_id,
            "contract_version": self.contract_version,
            "tool_version": self.tool_version,
            "operator": self.operator,
            "config_sha256": self.config_sha256,
            "synthetic": self.synthetic,
            "status": self.status,
            "inputs": [item.to_dict() for item in self.inputs],
        }


# ---------------------------------------------------------------------------
# Loading and contract structure
# ---------------------------------------------------------------------------


def load_contract(path: str | Path) -> dict[str, Any]:
    contract_path = Path(path)
    try:
        with contract_path.open("r", encoding="utf-8") as handle:
            contract = json.load(handle)
    except FileNotFoundError as exc:
        raise ContractError(f"contract not found: {contract_path}") from exc
    except json.JSONDecodeError as exc:
        raise ContractError(f"invalid JSON in {contract_path}: {exc}") from exc
    if not isinstance(contract, dict):
        raise ContractError("contract root must be a JSON object")
    for key in ("contract", "conventions", "validation_rules", "datasets", "ingest"):
        if key not in contract:
            raise ContractError(f"contract missing required section: {key}")
    return contract


def _metadata_issues(contract: dict[str, Any]) -> list[Issue]:
    issues: list[Issue] = []
    required = contract["conventions"].get("provenance", {}).get("required_metadata_fields", [])
    for dataset in contract["datasets"]:
        dataset_id = dataset.get("dataset_id", "<missing>")
        for key in required:
            value = dataset.get(key)
            if value is None or value == "" or value == []:
                issues.append(
                    Issue("ERROR", "VR-010", dataset_id, None, key,
                          f"required dataset metadata '{key}' is missing or empty")
                )
        schema = dataset.get("schema")
        if not schema:
            continue
        names = {definition.get("name") for definition in schema.get("fields", [])}
        record_fields = contract["conventions"].get("provenance", {}).get("required_record_fields", [])
        for key in record_fields:
            if key not in names:
                issues.append(
                    Issue("ERROR", "VR-010", dataset_id, None, key,
                          f"required record provenance field '{key}' is absent from schema")
                )
    return issues


def validate_contract_structure(contract: dict[str, Any]) -> list[Issue]:
    """Check internal consistency of AQS-DC v1.0.0."""
    issues: list[Issue] = []
    seen_datasets: set[str] = set()
    seen_rules: set[str] = set()

    for rule in contract["validation_rules"]:
        rule_id = rule.get("id")
        if not rule_id or rule_id in seen_rules:
            issues.append(
                Issue("ERROR", "VR-011", "<contract>", None, None,
                      f"duplicate or missing validation rule id: {rule_id}")
            )
        else:
            seen_rules.add(rule_id)
        if rule.get("severity") not in {"ERROR", "WARNING"}:
            issues.append(
                Issue("ERROR", "VR-011", "<contract>", None, None,
                      f"rule {rule_id} has invalid severity")
            )

    for dataset in contract["datasets"]:
        dataset_id = dataset.get("dataset_id")
        if not dataset_id or dataset_id in seen_datasets:
            issues.append(
                Issue("ERROR", "VR-011", dataset_id or "<missing>", None, None,
                      "duplicate or missing dataset_id")
            )
        else:
            seen_datasets.add(dataset_id)

        schema = dataset.get("schema")
        if not schema:
            continue
        fields = schema.get("fields", [])
        if not fields:
            issues.append(
                Issue("ERROR", "VR-011", dataset_id, None, None, "active schema has no fields")
            )
            continue
        names: set[str] = set()
        quality_definition = next(
            (definition for definition in fields if definition.get("name") == "quality_flag"), None
        )
        quality_allowed = set(quality_definition.get("allowed_values", [])) if quality_definition else set()
        for definition in fields:
            name = definition.get("name")
            if not name or name in names:
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, name,
                          "duplicate or missing field name")
                )
                continue
            names.add(name)
            if definition.get("type") not in _SUPPORTED_TYPES:
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, name,
                          f"unsupported type '{definition.get('type')}'")
                )
            if not isinstance(definition.get("required"), bool) or not isinstance(definition.get("nullable"), bool):
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, name,
                          "required and nullable must be booleans")
                )
            if "allowed_values" in definition:
                allowed = definition["allowed_values"]
                if not isinstance(allowed, list) or not allowed:
                    issues.append(
                        Issue("ERROR", "VR-011", dataset_id, None, name,
                              "allowed_values must be a non-empty list")
                    )
            if "pattern" in definition:
                try:
                    re.compile(definition["pattern"])
                except re.error as exc:
                    issues.append(
                        Issue("ERROR", "VR-011", dataset_id, None, name,
                              f"invalid regex pattern: {exc}")
                    )
            minimum = definition.get("minimum")
            maximum = definition.get("maximum")
            if minimum is not None and maximum is not None and minimum > maximum:
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, name,
                          "minimum is greater than maximum")
                )
            if "nullable_when_quality_flags" in definition:
                conditional_flags = definition["nullable_when_quality_flags"]
                if not isinstance(conditional_flags, list) or not all(isinstance(f, str) for f in conditional_flags):
                    issues.append(
                        Issue("ERROR", "VR-011", dataset_id, None, name,
                              "nullable_when_quality_flags must be a list of strings")
                    )
                elif quality_allowed and not set(conditional_flags).issubset(quality_allowed):
                    issues.append(
                        Issue("ERROR", "VR-011", dataset_id, None, name,
                              "nullable_when_quality_flags contains flags not allowed for this dataset")
                    )
        if ("period_start" in names) != ("period_end" in names):
            issues.append(
                Issue("ERROR", "VR-011", dataset_id, None, None,
                      "period_start and period_end must both be declared")
            )
        for constraint in schema.get("unique_constraints", []):
            if not constraint or not set(constraint).issubset(names):
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, None,
                          f"unique constraint references unknown field(s): {constraint}")
                )
        for pair in schema.get("unit_pairs", []):
            if len(pair) != 2 or not set(pair).issubset(names):
                issues.append(
                    Issue("ERROR", "VR-011", dataset_id, None, None,
                          f"unit pair references unknown field(s): {pair}")
                )

    conventions = contract["conventions"]
    for key in ("datetime_requires_utc_offset", "study_period", "crs_allowed_for_tabular_csv", "allowed_units"):
        if key not in conventions.get("timestamps", {}) and key not in conventions.get("coordinates", {}) and key not in conventions.get("units", {}):
            issues.append(
                Issue("ERROR", "VR-011", "<contract>", None, None,
                      f"missing W2 convention: {key}")
            )
    issues.extend(_metadata_issues(contract))
    return issues


# ---------------------------------------------------------------------------
# Value parsing and CSV validation
# ---------------------------------------------------------------------------


def _parse_value(raw: str, value_type: str) -> None:
    if value_type == "string":
        return
    if value_type == "date":
        date.fromisoformat(raw)
        return
    if value_type == "datetime":
        if not _DATETIME_OFFSET_RE.search(raw):
            raise ValueError("datetime must include an explicit UTC offset (Z or +/-HH:MM)")
        normalised = raw[:-1] + "+00:00" if raw.endswith("Z") else raw
        datetime.fromisoformat(normalised)
        return
    if value_type in {"decimal", "integer"}:
        try:
            number = Decimal(raw)
        except InvalidOperation as exc:  # pragma: no cover - defensive
            raise ValueError("not a decimal number") from exc
        if not number.is_finite():
            raise ValueError("non-finite numbers are not measurements")
        if value_type == "integer" and number != number.to_integral_value():
            raise ValueError("not an integer")
        return
    raise ValueError(f"unsupported field type: {value_type}")


def _find_dataset(contract: dict[str, Any], dataset_id: str) -> dict[str, Any]:
    for dataset in contract["datasets"]:
        if dataset.get("dataset_id") == dataset_id:
            return dataset
    raise ContractError(f"unknown dataset_id: {dataset_id}")


def file_sha256(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_csv(csv_path: str | Path, dataset_id: str, contract: dict[str, Any]) -> FileReport:
    """Validate one CSV without modifying it."""
    path = Path(csv_path)
    dataset = _find_dataset(contract, dataset_id)
    schema = dataset.get("schema")
    if not schema or not schema.get("fields"):
        raise ContractError(f"dataset {dataset_id} has no active CSV schema")

    report = FileReport(
        dataset_id=dataset_id,
        path=str(path),
        sha256=file_sha256(path) if path.exists() else "",
        rows_read=0,
    )

    try:
        handle = path.open("r", encoding="utf-8-sig", newline="")
    except FileNotFoundError:
        report.issues.append(
            Issue("ERROR", "VR-001", dataset_id, None, None, f"CSV file not found: {path}")
        )
        return report.finalise()

    with handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames or []
        field_defs = schema["fields"]
        fields_by_name = {definition["name"]: definition for definition in field_defs}
        header_contract = contract["contract"]
        conventions = contract["conventions"]

        for definition in field_defs:
            if definition["required"] and definition["name"] not in header:
                report.issues.append(
                    Issue("ERROR", "VR-001", dataset_id, None, definition["name"],
                          "required column is missing from CSV header")
                )
        extra = sorted(set(header) - set(fields_by_name))
        if extra:
            report.issues.append(
                Issue("WARNING", "VR-002", dataset_id, None, None,
                      f"undefined column(s) in CSV header: {', '.join(extra)}")
            )
        if len(header) != len(set(header)):
            report.issues.append(
                Issue("ERROR", "VR-001", dataset_id, None, None,
                      "CSV header contains duplicate column names")
            )

        coord_ranges = {
            "longitude": conventions.get("coordinates", {}).get("longitude_range"),
            "latitude": conventions.get("coordinates", {}).get("latitude_range"),
        }
        allowed_crs = set(conventions.get("coordinates", {}).get("crs_allowed_for_tabular_csv", []))
        allowed_units = conventions.get("units", {}).get("allowed_units", {})
        reason_codes = set(conventions.get("missing_values", {}).get("reason_codes", []))
        quality = conventions.get("quality", {})
        no_value_flags = set(quality.get("no_value_flags", []))
        study_period = conventions.get("timestamps", {}).get("study_period", {})
        period_start = date.fromisoformat(study_period["start"]) if study_period else None
        period_end = date.fromisoformat(study_period["end"]) if study_period else None

        seen_keys: dict[tuple[str, ...], int] = {}
        for row_number, row in enumerate(reader, start=1):
            report.rows_read += 1
            if None in row:
                report.issues.append(
                    Issue("ERROR", "VR-001", dataset_id, row_number, None,
                          "CSV row contains more values than the header defines")
                )
            present: dict[str, str] = {}
            raw_quality = row.get("quality_flag")
            quality_value = raw_quality.strip() if isinstance(raw_quality, str) else ""

            for definition in field_defs:
                name = definition["name"]
                raw = row.get(name)
                value = raw.strip() if isinstance(raw, str) else ""
                present[name] = value
                conditional_flags = set(definition.get("nullable_when_quality_flags", []))
                conditionally_nullable = bool(conditional_flags) and quality_value in conditional_flags
                if not value:
                    if definition["required"] and not definition["nullable"] and not conditionally_nullable:
                        report.issues.append(
                            Issue("ERROR", "VR-003", dataset_id, row_number, name,
                                  "empty value in non-nullable field")
                        )
                    continue

                value_type = definition["type"]
                try:
                    _parse_value(value, value_type)
                except (ValueError, TypeError) as exc:
                    report.issues.append(
                        Issue("ERROR", "VR-017" if value_type == "datetime" else "VR-004",
                              dataset_id, row_number, name,
                              f"value {value!r} does not parse as {value_type}: {exc}")
                    )
                    continue

                if value_type in {"decimal", "integer"}:
                    number = Decimal(value)
                    minimum = definition.get("minimum")
                    maximum = definition.get("maximum")
                    if minimum is not None and number < Decimal(str(minimum)):
                        report.issues.append(
                            Issue("ERROR", "VR-004", dataset_id, row_number, name,
                                  f"value {value} is below minimum {minimum}")
                        )
                    if maximum is not None and number > Decimal(str(maximum)):
                        report.issues.append(
                            Issue("ERROR", "VR-004", dataset_id, row_number, name,
                                  f"value {value} is above maximum {maximum}")
                        )

                allowed = definition.get("allowed_values")
                if allowed is not None and value not in allowed:
                    report.issues.append(
                        Issue("ERROR", "VR-006", dataset_id, row_number, name,
                              f"value {value!r} is not in allowed_values {allowed}")
                    )
                pattern = definition.get("pattern")
                if pattern is not None and re.fullmatch(pattern, value) is None:
                    report.issues.append(
                        Issue("ERROR", "VR-007", dataset_id, row_number, name,
                              f"value {value!r} does not match pattern {pattern}")
                    )
                if name in coord_ranges and coord_ranges[name]:
                    bounds = coord_ranges[name]
                    coordinate_value = Decimal(value)
                    if not (Decimal(str(bounds[0])) <= coordinate_value <= Decimal(str(bounds[1]))):
                        report.issues.append(
                            Issue("ERROR", "VR-005", dataset_id, row_number, name,
                                  f"coordinate {value} outside global range {bounds}")
                        )
                if name == "crs" and allowed_crs and value not in allowed_crs:
                    report.issues.append(
                        Issue("ERROR", "VR-019", dataset_id, row_number, name,
                              f"CRS {value!r} is not allowed for tabular CSV: {sorted(allowed_crs)}")
                    )
                if name in _UNIT_FIELD_TO_KEY:
                    unit_key = _UNIT_FIELD_TO_KEY[name]
                    unit_allowed = set(allowed_units.get(unit_key, []))
                    if unit_allowed and value not in unit_allowed:
                        report.issues.append(
                            Issue("ERROR", "VR-020", dataset_id, row_number, name,
                                  f"unit {value!r} is not canonical for {unit_key}: {sorted(unit_allowed)}")
                        )
                if name in _DATE_FIELDS and period_start and period_end:
                    observed = date.fromisoformat(value)
                    if not (period_start <= observed <= period_end):
                        report.issues.append(
                            Issue("WARNING", "VR-018", dataset_id, row_number, name,
                                  f"date {value} is outside provisional study period "
                                  f"{period_start.isoformat()}..{period_end.isoformat()}")
                        )

            for value_field, unit_field in schema.get("unit_pairs", []):
                if present.get(value_field) and not present.get(unit_field):
                    report.issues.append(
                        Issue("ERROR", "VR-009", dataset_id, row_number, unit_field,
                              f"unit missing while {value_field} is present")
                    )

            for definition in field_defs:
                conditional_flags = definition.get("nullable_when_quality_flags")
                if not conditional_flags:
                    continue
                value_field = definition["name"]
                if quality_value in conditional_flags and present.get(value_field):
                    report.issues.append(
                        Issue("ERROR", "VR-012", dataset_id, row_number, value_field,
                              f"value present while quality_flag={quality_value} means no reliable value")
                    )
                if quality_value not in no_value_flags or present.get(value_field):
                    continue
                reason_present = bool(present.get("missing_reason"))
                if not reason_present and present.get("missing_reason_map"):
                    try:
                        parsed = json.loads(present["missing_reason_map"])
                        if isinstance(parsed, dict) and parsed.get(value_field) in reason_codes:
                            reason_present = True
                    except (ValueError, TypeError):
                        pass
                if not reason_present:
                    report.issues.append(
                        Issue("ERROR", "VR-013", dataset_id, row_number, value_field,
                              f"no-value quality_flag={quality_value} requires a reason for empty {value_field}")
                    )

            expected_id = dataset_id
            actual_id = present.get("dataset_id", "")
            if actual_id and actual_id != expected_id and not actual_id.startswith(expected_id + "-v"):
                report.issues.append(
                    Issue("ERROR", "VR-014", dataset_id, row_number, "dataset_id",
                          f"row dataset_id {actual_id!r} does not match selected dataset {expected_id!r}")
                )

            start = present.get("period_start", "")
            end = present.get("period_end", "")
            if start and end:
                try:
                    if date.fromisoformat(end) < date.fromisoformat(start):
                        report.issues.append(
                            Issue("ERROR", "VR-015", dataset_id, row_number, "period_end",
                                  "period_end precedes period_start")
                        )
                except ValueError:
                    pass

            empty_optional = [
                definition["name"]
                for definition in field_defs
                if definition["name"] in header
                and (not definition["required"]
                     or quality_value in definition.get("nullable_when_quality_flags", []))
                and definition["name"] not in {"missing_reason", "missing_reason_map"}
                and not present.get(definition["name"])
            ]
            single_reason = present.get("missing_reason", "")
            reason_map_raw = present.get("missing_reason_map", "")
            reason_map: dict[str, str] = {}
            if reason_map_raw:
                try:
                    parsed_map = json.loads(reason_map_raw)
                    if not isinstance(parsed_map, dict):
                        raise ValueError("not a JSON object")
                    for key, value in parsed_map.items():
                        if key not in fields_by_name or value not in reason_codes:
                            raise ValueError("unknown field or invalid reason code")
                    reason_map = parsed_map
                except (ValueError, TypeError) as exc:
                    report.issues.append(
                        Issue("ERROR", "VR-016", dataset_id, row_number, "missing_reason_map",
                              f"invalid missing_reason_map: {exc}")
                    )
                    reason_map = {}
            if reason_map and set(reason_map) != set(empty_optional):
                report.issues.append(
                    Issue("ERROR", "VR-016", dataset_id, row_number, "missing_reason_map",
                          "missing_reason_map keys must exactly match empty optional fields; mismatch: "
                          + ", ".join(sorted(set(reason_map) ^ set(empty_optional))))
                )
            if not single_reason and not reason_map and empty_optional:
                report.issues.append(
                    Issue("ERROR", "VR-016", dataset_id, row_number, "missing_reason",
                          "empty optional fields require missing_reason or missing_reason_map: "
                          + ", ".join(empty_optional))
                )

            for constraint in schema.get("unique_constraints", []):
                key = tuple(present.get(name, "") for name in constraint)
                if key in seen_keys:
                    first_row = seen_keys[key]
                    report.issues.append(
                        Issue("ERROR", "VR-008", dataset_id, row_number, ", ".join(constraint),
                              f"duplicate of unique constraint {list(constraint)} first seen at data row {first_row}")
                    )
                else:
                    seen_keys[key] = row_number

        if report.rows_read == 0:
            report.issues.append(
                Issue("WARNING", "VR-002", dataset_id, None, None, "CSV contains no data rows")
            )

    LOGGER.info("Validated %s: %d rows, %s", path, report.rows_read, report.finalise().status)
    return report.finalise()


# ---------------------------------------------------------------------------
# Batch runs
# ---------------------------------------------------------------------------


def run_checks(
    config: dict[str, Any],
    contract: dict[str, Any],
    *,
    run_id: str | None = None,
    operator: str | None = None,
    redact_prefix: str | Path | None = None,
) -> BatchReport:
    """Run a configured batch of CSV checks and return a structured report."""
    if not isinstance(config, dict):
        raise ContractError("run config must be a JSON object")
    if "synthetic" in config and not isinstance(config["synthetic"], bool):
        raise ContractError("run config 'synthetic' must be a boolean")
    inputs = config.get("inputs")
    if not isinstance(inputs, list) or not inputs:
        raise ContractError("run config must contain a non-empty 'inputs' list")
    config_sha256 = hashlib.sha256(
        json.dumps(config, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    header_contract = contract["contract"]
    batch = BatchReport(
        run_id=run_id or f"AQS-W2-{datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')}",
        run_timestamp_utc=datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        contract_id=header_contract.get("id", "UNKNOWN"),
        contract_version=header_contract.get("version", "UNKNOWN"),
        tool_version=TOOL_VERSION,
        operator=operator or config.get("operator", "unspecified"),
        config_sha256=config_sha256,
        synthetic=bool(config.get("synthetic", False)),
    )
    prefix = str(redact_prefix) if redact_prefix else None
    for item in inputs:
        if not isinstance(item, dict) or "dataset_id" not in item or "path" not in item:
            raise ContractError("each input must define 'dataset_id' and 'path'")
        if not all(isinstance(item[key], str) and item[key].strip() for key in ("dataset_id", "path")):
            raise ContractError("input 'dataset_id' and 'path' must be non-empty strings")
        file_report = validate_csv(item["path"], item["dataset_id"], contract)
        if prefix and file_report.path.startswith(prefix):
            file_report.path = "<synthetic-fixture>" + file_report.path[len(prefix):].replace("\\", "/")
        batch.inputs.append(file_report)
    return batch.finalise()


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _print_json(payload: dict[str, Any]) -> None:
    print(json.dumps(payload, indent=2, ensure_ascii=False))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="aquainsar_w2.ingest",
        description="AquaInSAR W2 read-only ingest/quality checks (no scientific analysis).",
    )
    parser.add_argument("--verbose", action="store_true", help="log progress to stderr")
    sub = parser.add_subparsers(dest="command", required=True)

    check_contract = sub.add_parser("check-contract", help="check AQS-DC internal consistency")
    check_contract.add_argument("--contract", required=True)

    check_csv = sub.add_parser("check-csv", help="validate one CSV against a dataset schema")
    check_csv.add_argument("--contract", required=True)
    check_csv.add_argument("--dataset", required=True)
    check_csv.add_argument("--csv", required=True)

    run = sub.add_parser("run-checks", help="run a configured batch and write a JSON report")
    run.add_argument("--contract", required=True)
    run.add_argument("--config", required=True)
    run.add_argument("--output", required=True)
    run.add_argument("--run-id")
    run.add_argument("--operator")
    run.add_argument("--redact-prefix")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = build_parser().parse_args(list(argv) if argv is not None else None)
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s %(name)s: %(message)s",
    )
    try:
        contract = load_contract(args.contract)
        issues = validate_contract_structure(contract)
        if any(issue.severity == "ERROR" for issue in issues):
            _print_json({
                "contract_id": contract["contract"].get("id"),
                "contract_version": contract["contract"].get("version"),
                "status": "FAIL",
                "issues": [asdict(issue) for issue in issues],
            })
            return 2
    except ContractError as exc:
        print(f"CONTRACT ERROR: {exc}", file=sys.stderr)
        return 2

    if args.command == "check-contract":
        _print_json({
            "contract_id": contract["contract"].get("id"),
            "contract_version": contract["contract"].get("version"),
            "status": "PASS",
            "issues": [asdict(issue) for issue in issues],
        })
        return 0

    if args.command == "check-csv":
        try:
            report = validate_csv(args.csv, args.dataset, contract)
        except ContractError as exc:
            print(f"DATASET ERROR: {exc}", file=sys.stderr)
            return 2
        _print_json(report.to_dict())
        return 1 if report.status == "FAIL" else 0

    try:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
        batch = run_checks(
            config,
            contract,
            run_id=args.run_id,
            operator=args.operator,
            redact_prefix=args.redact_prefix,
        )
        output_path = Path(args.output)
        protected_paths = [Path(args.contract), Path(args.config)]
        protected_paths.extend(Path(item["path"]) for item in config["inputs"])
        for source in protected_paths:
            if (output_path.resolve() == source.resolve()
                    or (output_path.exists() and source.exists() and output_path.samefile(source))):
                raise ContractError(f"report output would overwrite a protected input: {source}")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(
            json.dumps(batch.to_dict(), indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
    except (OSError, json.JSONDecodeError, ContractError) as exc:
        print(f"RUN ERROR: {exc}", file=sys.stderr)
        return 2
    LOGGER.info("Wrote batch report to %s with status %s", output_path, batch.status)
    _print_json({"status": batch.status, "output": str(output_path), "inputs": len(batch.inputs)})
    return 1 if batch.status == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
