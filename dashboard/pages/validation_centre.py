from pathlib import Path
import hashlib
import json

import numpy as np
import pandas as pd
import streamlit as st

from dashboard.config import PROJECT_ROOT


SUPPORTED_EXTENSIONS = {".csv", ".parquet", ".json"}

CORE_RETURNS_RELATIVE = (
    "data/processed/mfdl03_all_markets_processed_returns.csv"
)

EXPECTED_MARKETS = [
    "Australia",
    "Brazil",
    "China",
    "Germany",
    "India",
    "Japan",
    "United Kingdom",
    "United States",
]

REQUIRED_COLUMNS = [
    "Date",
    "Country",
    "Ticker",
    "Simple_Return",
    "Log_Return",
]

IMPORTANT_PATHS = [
    "data/raw",
    "data/interim",
    "data/processed",
    "data/external",
    "data/metadata",
    "outputs",
    "outputs/figures",
    "outputs/tables",
    "outputs/models",
    "outputs/diagnostics",
    "outputs/forecasts",
    "outputs/results",
    "notebooks",
    "src",
    "dashboard",
]


def project_root():
    return Path(PROJECT_ROOT).resolve()


def safe_project_path(relative_path):
    root = project_root()
    candidate = (root / relative_path).resolve()

    if candidate != root and root not in candidate.parents:
        raise ValueError("Path is outside the project root.")

    return candidate


def discover_project_artifacts():
    root = project_root()
    records = []

    excluded_directories = {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        ".ipynb_checkpoints",
    }

    for path in root.rglob("*"):
        if not path.is_file():
            continue

        if any(part in excluded_directories for part in path.parts):
            continue

        if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        try:
            stat = path.stat()
            records.append({
                "Relative path": str(path.relative_to(root)),
                "File name": path.name,
                "Extension": path.suffix.lower(),
                "Size (MB)": stat.st_size / (1024 * 1024),
                "Modified": pd.Timestamp(stat.st_mtime, unit="s"),
            })
        except OSError:
            continue

    return pd.DataFrame(records)


def load_core_returns():
    path = safe_project_path(CORE_RETURNS_RELATIVE)

    if not path.is_file():
        return pd.DataFrame()

    return pd.read_csv(path, low_memory=False)


def validate_core_returns(df):
    checks = []

    def add(name, status, value, details):
        checks.append({
            "Validation": name,
            "Status": status,
            "Value": value,
            "Details": details,
        })

    if df.empty:
        add(
            "Core returns file",
            "FAIL",
            0,
            "Core returns dataset is missing or empty."
        )
        return pd.DataFrame(checks)

    add(
        "Core returns file",
        "PASS",
        len(df),
        "Dataset loaded successfully."
    )

    missing_columns = [
        col for col in REQUIRED_COLUMNS if col not in df.columns
    ]

    add(
        "Required columns",
        "PASS" if not missing_columns else "FAIL",
        len(REQUIRED_COLUMNS) - len(missing_columns),
        "All required columns present."
        if not missing_columns
        else f"Missing: {missing_columns}"
    )

    if "Date" in df.columns:
        dates = pd.to_datetime(df["Date"], errors="coerce")
        invalid_dates = int(dates.isna().sum())

        add(
            "Date validity",
            "PASS" if invalid_dates == 0 else "FAIL",
            invalid_dates,
            "Invalid or missing dates."
        )

        valid_dates = dates.dropna()

        if not valid_dates.empty:
            add(
                "Date coverage",
                "PASS",
                f"{valid_dates.min().date()} to {valid_dates.max().date()}",
                "Observed dataset date range."
            )

    if "Country" in df.columns:
        markets = sorted(df["Country"].dropna().astype(str).unique())
        unexpected = sorted(set(markets) - set(EXPECTED_MARKETS))

        add(
            "Market coverage",
            "PASS" if not unexpected else "WARN",
            len(markets),
            f"Markets: {', '.join(markets)}"
            + (f"; unexpected: {unexpected}" if unexpected else "")
        )

        missing_markets = sorted(set(EXPECTED_MARKETS) - set(markets))

        add(
            "Expected markets",
            "PASS" if not missing_markets else "WARN",
            len(EXPECTED_MARKETS) - len(missing_markets),
            "All expected markets present."
            if not missing_markets
            else f"Missing: {missing_markets}"
        )

    if {"Country", "Date"}.issubset(df.columns):
        duplicate_count = int(
            df.assign(
                _date=pd.to_datetime(df["Date"], errors="coerce")
            ).duplicated(["Country", "_date"]).sum()
        )

        add(
            "Duplicate market-date rows",
            "PASS" if duplicate_count == 0 else "FAIL",
            duplicate_count,
            "Duplicate country-date observations."
        )

    if "Country" in df.columns:
        missing_country = int(df["Country"].isna().sum())
        add(
            "Missing market identifiers",
            "PASS" if missing_country == 0 else "FAIL",
            missing_country,
            "Missing country identifiers."
        )

    numeric_columns = [
        col for col in ["Simple_Return", "Log_Return"]
        if col in df.columns
    ]

    for col in numeric_columns:
        values = pd.to_numeric(df[col], errors="coerce")
        nonfinite = int((~np.isfinite(values)).sum())

        add(
            f"{col} finite values",
            "PASS" if nonfinite == 0 else "FAIL",
            nonfinite,
            "Non-finite or non-numeric observations."
        )

    missing_total = int(df.isna().sum().sum())

    add(
        "Missing values",
        "PASS" if missing_total == 0 else "WARN",
        missing_total,
        "Total missing cells across all columns."
    )

    return pd.DataFrame(checks)


def validate_project_structure():
    records = []

    for relative in IMPORTANT_PATHS:
        path = safe_project_path(relative)
        exists = path.is_dir()

        records.append({
            "Project directory": relative,
            "Status": "Present" if exists else "Not found",
            "Exists": exists,
        })

    for relative in [
        "app.py",
        "requirements.txt",
        "README.md",
        "README_DASHBOARD.md",
    ]:
        path = safe_project_path(relative)
        exists = path.is_file()

        records.append({
            "Project directory": relative,
            "Status": "Present" if exists else "Not found",
            "Exists": exists,
        })

    return pd.DataFrame(records)


def calculate_artifact_summary(artifacts):
    if artifacts.empty:
        return pd.DataFrame()

    return (
        artifacts.groupby("Extension")
        .agg(
            Files=("File name", "count"),
            Total_MB=("Size (MB)", "sum"),
            Largest_MB=("Size (MB)", "max"),
        )
        .reset_index()
        .sort_values("Files", ascending=False)
    )


def calculate_sha256(relative_path):
    path = safe_project_path(relative_path)
    digest = hashlib.sha256()

    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)

    return digest.hexdigest()


def render_validation_centre():
    st.title("Validation & Data Centre")
    st.caption(
        "Project integrity, dataset validation, artifact discovery "
        "and reproducibility-oriented inspection."
    )

    st.info(
        "This is a read-only validation interface. It does not modify "
        "source data, analytical outputs, notebooks or model artifacts."
    )

    # Load project inventories
    with st.spinner("Inspecting project files and validation data..."):
        artifacts = discover_project_artifacts()
        core = load_core_returns()
        validation = validate_core_returns(core)
        structure = validate_project_structure()
        artifact_summary = calculate_artifact_summary(artifacts)

    # Summary metrics
    total_files = len(artifacts)
    total_size = (
        artifacts["Size (MB)"].sum()
        if not artifacts.empty else 0
    )

    passed = (
        int((validation["Status"] == "PASS").sum())
        if not validation.empty else 0
    )
    failed = (
        int((validation["Status"] == "FAIL").sum())
        if not validation.empty else 0
    )
    warnings = (
        int((validation["Status"] == "WARN").sum())
        if not validation.empty else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Supported artifacts", f"{total_files:,}")
    c2.metric("Artifact storage", f"{total_size:,.2f} MB")
    c3.metric("Validation passed", f"{passed:,}")
    c4.metric("Validation failures", f"{failed:,}")

    st.divider()

    tabs = st.tabs([
        "Project Health",
        "Core Data Validation",
        "Artifact Inventory",
        "Data Explorer",
        "Integrity & Checksums"
    ])

    # 1. Project health
    with tabs[0]:
        st.subheader("Project Structure")

        st.dataframe(
            structure,
            width="stretch",
            hide_index=True
        )

        missing = structure[structure["Exists"] == False]

        if missing.empty:
            st.success("All inspected project directories and files are present.")
        else:
            st.warning(
                f"{len(missing)} inspected project paths are not present. "
                "Some paths may be optional."
            )

        st.markdown("#### Analytical artifact distribution")

        if not artifact_summary.empty:
            st.dataframe(
                artifact_summary,
                width="stretch",
                hide_index=True
            )

            import plotly.express as px

            fig = px.pie(
                artifact_summary,
                names="Extension",
                values="Files",
                hole=0.55,
                title="Supported artifact composition",
                template="plotly_white"
            )
            fig.update_layout(height=420)
            st.plotly_chart(fig, width="stretch")

    # 2. Core data validation
    with tabs[1]:
        st.subheader("Core Returns Dataset Validation")

        if core.empty:
            st.error(
                f"Core dataset not found: {CORE_RETURNS_RELATIVE}"
            )
        else:
            a, b, c = st.columns(3)

            a.metric("Observations", f"{len(core):,}")
            b.metric("Columns", f"{len(core.columns):,}")
            c.metric(
                "Markets",
                f"{core['Country'].nunique():,}"
                if "Country" in core.columns else "N/A"
            )

            st.markdown("#### Validation checks")

            st.dataframe(
                validation,
                width="stretch",
                hide_index=True
            )

            if failed == 0 and not validation.empty:
                st.success("No failed core-data validation checks.")
            else:
                st.error(f"{failed} core-data validation checks failed.")

            st.download_button(
                "Download validation report",
                data=validation.to_csv(index=False).encode("utf-8"),
                file_name="mfdl_core_data_validation.csv",
                mime="text/csv"
            )

            with st.expander("Core dataset preview"):
                st.dataframe(
                    core.head(100),
                    width="stretch",
                    hide_index=True
                )

    # 3. Artifact inventory
    with tabs[2]:
        st.subheader("Analytical Artifact Inventory")

        if artifacts.empty:
            st.warning("No supported analytical artifacts were discovered.")
        else:
            extensions = sorted(artifacts["Extension"].unique())
            selected_extensions = st.multiselect(
                "Filter by file type",
                extensions,
                default=extensions,
                key="validation_extensions"
            )

            minimum_size = st.number_input(
                "Minimum file size (MB)",
                min_value=0.0,
                max_value=float(max(artifacts["Size (MB)"].max(), 1.0)),
                value=0.0,
                step=0.1,
                key="validation_min_size"
            )

            filtered = artifacts[
                artifacts["Extension"].isin(selected_extensions)
                & (artifacts["Size (MB)"] >= minimum_size)
            ].copy()

            filtered = filtered.sort_values(
                "Size (MB)", ascending=False
            )

            st.caption(
                f"{len(filtered):,} matching artifacts "
                f"out of {len(artifacts):,} discovered."
            )

            st.dataframe(
                filtered,
                width="stretch",
                hide_index=True
            )

            st.download_button(
                "Download artifact inventory",
                data=artifacts.to_csv(index=False).encode("utf-8"),
                file_name="mfdl_artifact_inventory.csv",
                mime="text/csv"
            )

    # 4. Safe data explorer
    with tabs[3]:
        st.subheader("Read-only Artifact Explorer")

        if artifacts.empty:
            st.info("No artifacts available.")
        else:
            choices = artifacts["Relative path"].tolist()

            selected = st.selectbox(
                "Select a supported artifact",
                choices,
                key="validation_artifact_selection"
            )

            selected_path = safe_project_path(selected)
            st.caption(
                f"Size: {selected_path.stat().st_size / (1024 * 1024):.3f} MB"
            )

            # Load only after explicit selection; limit automatic loading.
            if st.button("Load selected artifact", key="load_validation_artifact"):
                try:
                    if selected_path.suffix.lower() == ".csv":
                        preview = pd.read_csv(
                            selected_path,
                            nrows=5000,
                            low_memory=False
                        )
                    elif selected_path.suffix.lower() == ".parquet":
                        preview = pd.read_parquet(selected_path)
                        preview = preview.head(5000)
                    elif selected_path.suffix.lower() == ".json":
                        preview = pd.read_json(selected_path)
                        preview = preview.head(5000)
                    else:
                        preview = pd.DataFrame()

                    st.session_state["mfdl_validation_preview"] = preview
                    st.session_state["mfdl_validation_preview_name"] = selected

                except Exception as exc:
                    st.error(f"Artifact could not be loaded: {exc}")

            preview = st.session_state.get(
                "mfdl_validation_preview", pd.DataFrame()
            )

            preview_name = st.session_state.get(
                "mfdl_validation_preview_name", ""
            )

            if not preview.empty and preview_name == selected:
                st.success(f"Loaded preview: {selected}")
                st.dataframe(
                    preview,
                    width="stretch",
                    hide_index=True
                )

    # 5. Integrity and checksums
    with tabs[4]:
        st.subheader("File Integrity and SHA-256")

        st.caption(
            "Checksums are calculated only for files explicitly selected. "
            "Large files may take longer to process."
        )

        checksum_candidates = [
            "app.py",
            "requirements.txt",
            "README.md",
            "README_DASHBOARD.md",
        ]

        existing_candidates = [
            path for path in checksum_candidates
            if safe_project_path(path).is_file()
        ]

        if existing_candidates:
            selected_checksum_file = st.selectbox(
                "Select project file",
                existing_candidates,
                key="validation_checksum_file"
            )

            if st.button("Calculate SHA-256", key="calculate_project_sha256"):
                try:
                    digest = calculate_sha256(selected_checksum_file)
                    st.code(digest, language="text")
                    st.caption(f"File: {selected_checksum_file}")
                except Exception as exc:
                    st.error(f"Checksum calculation failed: {exc}")

        st.markdown("#### Validation status")

        st.write({
            "Core dataset loaded": not core.empty,
            "Artifact discovery completed": True,
            "Project structure inspected": not structure.empty,
            "Validation checks": len(validation),
            "Failed checks": failed,
            "Warnings": warnings,
        })

    st.divider()
    st.caption(
        "MFDL-Finance | Validation & Data Centre | Read-only project interface"
    )


def render_page():
    """Compatibility alias for dashboard navigation."""
    render_validation_centre()
