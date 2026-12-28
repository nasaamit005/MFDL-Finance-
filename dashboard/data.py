
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import streamlit as st

from dashboard.config import PROJECT_ROOT, CORE_RETURNS_FILE


SUPPORTED_TABLE_SUFFIXES = {".csv", ".parquet", ".pq", ".json"}

CORE_REQUIRED_COLUMNS = {
    "Date",
    "Country",
    "Ticker",
    "Simple_Return",
    "Log_Return",
}


def resolve_project_path(relative_path: str | Path) -> Path:
    """
    Resolve a path strictly inside the configured project directory.
    Absolute paths and path traversal outside the project are rejected.
    """

    candidate = Path(relative_path)

    if candidate.is_absolute():
        raise ValueError("Absolute paths are not permitted.")

    resolved = (PROJECT_ROOT / candidate).resolve()

    try:
        resolved.relative_to(PROJECT_ROOT.resolve())
    except ValueError as exc:
        raise ValueError(
            "Requested path is outside the configured project directory."
        ) from exc

    return resolved


@st.cache_data(show_spinner=False, max_entries=32)
def _read_table_cached(
    file_path: str,
    modified_time_ns: int,
    file_size: int,
) -> pd.DataFrame:
    """
    Read and cache a supported analytical table.

    File metadata is included in the cache key so that a changed file
    does not silently reuse an older cached version.
    """

    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".csv":
        frame = pd.read_csv(path, low_memory=False)

    elif suffix in {".parquet", ".pq"}:
        frame = pd.read_parquet(path)

    elif suffix == ".json":
        with path.open("r", encoding="utf-8") as handle:
            payload = json.load(handle)

        if isinstance(payload, list):
            frame = pd.DataFrame(payload)

        elif isinstance(payload, dict):
            try:
                frame = pd.json_normalize(payload)
            except (ValueError, TypeError):
                frame = pd.DataFrame([payload])

        else:
            raise ValueError(
                f"Unsupported JSON structure in {path.name}"
            )

    else:
        raise ValueError(
            f"Unsupported analytical file type: {suffix}"
        )

    return frame


def load_table(relative_path: str | Path) -> pd.DataFrame:
    """
    Load a project-relative CSV, Parquet or JSON artifact.
    """

    path = resolve_project_path(relative_path)

    if not path.exists():
        raise FileNotFoundError(f"Artifact not found: {path}")

    if not path.is_file():
        raise ValueError(f"Requested artifact is not a file: {path}")

    if path.suffix.lower() not in SUPPORTED_TABLE_SUFFIXES:
        raise ValueError(
            f"Unsupported artifact extension: {path.suffix}"
        )

    stat = path.stat()

    return _read_table_cached(
        str(path),
        stat.st_mtime_ns,
        stat.st_size,
    )


def load_core_returns() -> pd.DataFrame:
    """
    Load the principal eight-market processed returns panel.
    """

    try:
        relative_path = CORE_RETURNS_FILE.resolve().relative_to(
            PROJECT_ROOT.resolve()
        )
    except ValueError as exc:
        raise ValueError(
            "Core returns file must be located inside PROJECT_ROOT."
        ) from exc

    frame = load_table(relative_path)

    missing = CORE_REQUIRED_COLUMNS.difference(frame.columns)

    if missing:
        raise ValueError(
            "Core returns file has an invalid schema. "
            f"Missing columns: {sorted(missing)}"
        )

    result = frame.copy()

    result["Date"] = pd.to_datetime(
        result["Date"],
        errors="coerce",
    )

    for column in ("Simple_Return", "Log_Return"):
        result[column] = pd.to_numeric(
            result[column],
            errors="coerce",
        )

    return result


def discover_artifacts(
    root: Path | None = None,
    suffixes: set[str] | None = None,
) -> pd.DataFrame:
    """
    Build a read-only inventory of analytical artifacts.
    """

    base = (root or PROJECT_ROOT).resolve()

    if not base.exists():
        return pd.DataFrame()

    allowed = suffixes or SUPPORTED_TABLE_SUFFIXES
    allowed = {item.lower() for item in allowed}

    records = []

    for path in base.rglob("*"):

        if not path.is_file():
            continue

        if path.suffix.lower() not in allowed:
            continue

        try:
            stat = path.stat()
            relative = path.relative_to(base)

            records.append({
                "File": path.name,
                "Relative Path": relative.as_posix(),
                "Extension": path.suffix.lower(),
                "Size (MB)": stat.st_size / (1024 ** 2),
                "Modified": pd.Timestamp(
                    stat.st_mtime,
                    unit="s",
                ),
                "Directory": relative.parent.as_posix(),
            })

        except (OSError, PermissionError):
            continue

    if not records:
        return pd.DataFrame(
            columns=[
                "File",
                "Relative Path",
                "Extension",
                "Size (MB)",
                "Modified",
                "Directory",
            ]
        )

    result = pd.DataFrame(records)

    return result.sort_values(
        "Relative Path"
    ).reset_index(drop=True)


def validate_core_returns(
    frame: pd.DataFrame,
) -> dict[str, Any]:
    """
    Produce descriptive integrity diagnostics without modifying data.
    """

    missing = sorted(
        CORE_REQUIRED_COLUMNS.difference(frame.columns)
    )

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    dates = pd.to_datetime(
        frame["Date"],
        errors="coerce",
    )

    log_returns = pd.to_numeric(
        frame["Log_Return"],
        errors="coerce",
    )

    simple_returns = pd.to_numeric(
        frame["Simple_Return"],
        errors="coerce",
    )

    valid_dates = dates.notna()
    valid_log_returns = np.isfinite(log_returns)
    valid_simple_returns = np.isfinite(simple_returns)

    duplicate_country_dates = frame.duplicated(
        subset=["Date", "Country"],
        keep=False,
    )

    return {
        "rows": int(len(frame)),
        "markets": int(frame["Country"].nunique()),
        "market_names": sorted(
            frame["Country"].dropna().astype(str).unique().tolist()
        ),
        "date_min": (
            dates.min().strftime("%Y-%m-%d")
            if valid_dates.any() else None
        ),
        "date_max": (
            dates.max().strftime("%Y-%m-%d")
            if valid_dates.any() else None
        ),
        "invalid_dates": int((~valid_dates).sum()),
        "nonfinite_log_returns": int((~valid_log_returns).sum()),
        "nonfinite_simple_returns": int(
            (~valid_simple_returns).sum()
        ),
        "duplicate_country_date_rows": int(
            duplicate_country_dates.sum()
        ),
        "missing_values": {
            column: int(frame[column].isna().sum())
            for column in CORE_REQUIRED_COLUMNS
        },
        "columns": frame.columns.tolist(),
    }


def validate_artifact_schema(
    relative_path: str | Path,
    required_columns: set[str] | list[str],
) -> dict[str, Any]:
    """
    Validate whether a project artifact contains required columns.
    """

    frame = load_table(relative_path)

    required = set(required_columns)
    missing = sorted(required.difference(frame.columns))

    return {
        "path": str(relative_path),
        "exists": True,
        "rows": int(len(frame)),
        "columns": frame.columns.tolist(),
        "required_columns": sorted(required),
        "missing_columns": missing,
        "valid": len(missing) == 0,
    }
