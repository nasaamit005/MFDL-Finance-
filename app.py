from __future__ import annotations

import json
import os
import hashlib
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

APP_TITLE = "MFDL-Finance"
DEFAULT_ROOT = os.environ.get("MFDL_DATA_ROOT", str(Path(__file__).resolve().parent))
SUPPORTED = {".csv", ".parquet", ".pq", ".json"}
MAX_PREVIEW_ROWS = 5000

st.set_page_config(
    page_title=f"{APP_TITLE} | Interactive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.block-container {padding-top: 1.25rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: rgba(120,120,120,.06); padding: 12px 14px; border-radius: 10px;}
.small-muted {color: #808495; font-size: .82rem;}
</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------------------
# Data discovery and safe loading
# ---------------------------------------------------------------------
@st.cache_data(show_spinner=False)
def discover_files(root_string: str) -> list[dict[str, Any]]:
    root = Path(root_string).expanduser()
    if not root.exists() or not root.is_dir():
        return []
    records = []
    excluded_parts = {".git", ".venv", "venv", "__pycache__", ".ipynb_checkpoints"}
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED:
            continue
        if any(part in excluded_parts for part in path.parts):
            continue
        try:
            stat = path.stat()
            records.append({
                "path": str(path),
                "relative": str(path.relative_to(root)),
                "name": path.name,
                "suffix": path.suffix.lower(),
                "bytes": stat.st_size,
                "modified": pd.Timestamp(stat.st_mtime, unit="s"),
            })
        except OSError:
            continue
    return sorted(records, key=lambda x: x["relative"].lower())


@st.cache_data(show_spinner=False)
def load_table(path_string: str, modified_ns: int) -> tuple[pd.DataFrame | None, str | None]:
    path = Path(path_string)
    try:
        suffix = path.suffix.lower()
        if suffix == ".csv":
            df = pd.read_csv(path, low_memory=False)
        elif suffix in {".parquet", ".pq"}:
            df = pd.read_parquet(path)
        elif suffix == ".json":
            try:
                df = pd.read_json(path)
            except ValueError:
                with path.open("r", encoding="utf-8") as f:
                    obj = json.load(f)
                if isinstance(obj, list):
                    df = pd.DataFrame(obj)
                elif isinstance(obj, dict):
                    # Preserve scalar metadata as a one-row table where possible.
                    df = pd.json_normalize(obj)
                else:
                    return None, "JSON content is not tabular."
        else:
            return None, "Unsupported file type."
        return df, None
    except Exception as exc:
        return None, f"{type(exc).__name__}: {exc}"


def format_bytes(value: int) -> str:
    value = float(value)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return f"{value:,.1f} {unit}"
        value /= 1024
    return f"{value:,.1f} GB"


def classify_artifact(relative_path: str) -> str:
    p = relative_path.lower()
    rules = [
        ("Risk", ["risk", "var", "es_", "expected_shortfall", "stress", "drawdown", "copula", "portfolio"]),
        ("Volatility", ["volatility", "garch", "arch", "variance", "vol_forecast"]),
        ("Regimes", ["regime", "cluster", "transition", "occupancy", "barycenter", "barycentre"]),
        ("Wasserstein", ["wasserstein", "transport", "embedding", "distance", "quantile"]),
        ("Evaluation", ["evaluation", "metric", "score", "benchmark", "forecast_accuracy", "brier", "log_score"]),
        ("Robustness", ["robust", "sensitivity", "stability", "stress_test"]),
        ("Validation", ["manifest", "checksum", "hash", "validation", "limitation", "reproducibility", "evidence"]),
        ("Market Data", ["return", "market", "price", "cleaned", "processed", "distribution", "descriptive"]),
    ]
    for category, terms in rules:
        if any(term in p for term in terms):
            return category
    return "Other"


def numeric_columns(df: pd.DataFrame) -> list[str]:
    return [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c])]


def find_column(columns, terms):
    lower = {str(c).lower(): c for c in columns}
    for term in terms:
        for key, original in lower.items():
            if term in key:
                return original
    return None


def parse_dates(df: pd.DataFrame) -> tuple[pd.DataFrame, str | None]:
    date_col = find_column(df.columns, ["date", "timestamp", "datetime", "time"])
    if date_col is None:
        return df, None
    out = df.copy()
    parsed = pd.to_datetime(out[date_col], errors="coerce")
    if parsed.notna().sum() > 0:
        out["__dashboard_date__"] = parsed
        return out, "__dashboard_date__"
    return df, None


def infer_market_col(df: pd.DataFrame):
    return find_column(df.columns, ["market", "country", "ticker", "asset", "symbol"])


def show_dataframe(df: pd.DataFrame, key: str, height: int = 340):
    st.dataframe(df.head(MAX_PREVIEW_ROWS), use_container_width=True, height=height, hide_index=True)
    if len(df) > MAX_PREVIEW_ROWS:
        st.caption(f"Showing the first {MAX_PREVIEW_ROWS:,} of {len(df):,} rows.")
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download displayed table as CSV", csv, file_name=f"{key}.csv", mime="text/csv")


def file_selector(files: list[dict], label: str, key: str, category: str | None = None):
    candidates = files if category is None else [f for f in files if classify_artifact(f["relative"]) == category]
    if not candidates:
        st.info(f"No supported files found for {category or 'this selection'}.")
        return None
    options = {f["relative"]: f for f in candidates}
    selected = st.selectbox(label, list(options.keys()), key=key)
    return options[selected]


def load_selected(record):
    if record is None:
        return None
    path = Path(record["path"])
    try:
        modified_ns = path.stat().st_mtime_ns
    except OSError:
        modified_ns = 0
    df, error = load_table(record["path"], modified_ns)
    if error:
        st.warning(f"Could not load `{record['relative']}`: {error}")
        return None
    return df


def numeric_chart(df: pd.DataFrame, title: str, date_col: str | None = None):
    cols = numeric_columns(df)
    if not cols:
        st.info("This artifact has no numeric columns to chart.")
        return
    y_col = st.selectbox("Numeric variable", cols, key=f"y_{title}")
    market_col = infer_market_col(df)
    if market_col:
        markets = sorted(df[market_col].dropna().astype(str).unique().tolist())
        if 1 < len(markets) <= 40:
            selected_markets = st.multiselect("Market / asset filter", markets, default=markets[:min(8, len(markets))], key=f"m_{title}")
            chart_df = df[df[market_col].astype(str).isin(selected_markets)].copy()
        else:
            chart_df = df.copy()
    else:
        chart_df = df.copy()
    if date_col and date_col in chart_df.columns:
        chart_df = chart_df.dropna(subset=[date_col]).sort_values(date_col)
        if len(chart_df):
            fig = px.line(chart_df, x=date_col, y=y_col, color=market_col if market_col and chart_df[market_col].nunique() <= 15 else None, title=title)
        else:
            fig = None
    else:
        fig = px.histogram(chart_df, x=y_col, color=market_col if market_col and chart_df[market_col].nunique() <= 12 else None, marginal="box", title=title)
    if fig is not None:
        fig.update_layout(height=470, legend_title_text=market_col or "")
        st.plotly_chart(fig, use_container_width=True)


def artifact_table(files, category=None, limit=100):
    records = files if category is None else [f for f in files if classify_artifact(f["relative"]) == category]
    if not records:
        st.info("No matching artifacts were discovered.")
        return
    view = pd.DataFrame([{
        "Artifact": r["relative"],
        "Type": r["suffix"].upper().lstrip("."),
        "Size": format_bytes(r["bytes"]),
        "Last modified": r["modified"].strftime("%Y-%m-%d %H:%M"),
        "Category": classify_artifact(r["relative"]),
    } for r in records[:limit]])
    show_dataframe(view, "artifact_inventory", 300)


# ---------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------
st.sidebar.markdown("# MFDL-Finance")
st.sidebar.caption("Interactive Quantitative Finance Dashboard")
root_input = st.sidebar.text_input("Project / data root", value=DEFAULT_ROOT, help="Folder containing outputs/, data/, logs/ and project artifacts.")
if st.sidebar.button("Refresh artifact index", use_container_width=True):
    discover_files.clear()
    load_table.clear()
    st.rerun()

root = Path(root_input).expanduser()
files = discover_files(str(root))
if not root.exists():
    st.sidebar.error("The selected project folder does not exist.")
elif not files:
    st.sidebar.warning("No CSV, Parquet or JSON artifacts found under this folder.")
else:
    st.sidebar.success(f"{len(files):,} supported artifacts indexed")

pages = [
    "Project Overview",
    "Market Data Explorer",
    "Distributional Analysis",
    "Wasserstein Geometry",
    "Regime Detection",
    "Volatility Modelling",
    "Financial Risk",
    "Model Evaluation",
    "Robustness Analysis",
    "Validation & Reproducibility",
    "Artifact Explorer",
]
page = st.sidebar.radio("Dashboard navigation", pages, index=0)
st.sidebar.divider()
st.sidebar.caption("Data are read from existing project files. This dashboard does not retrain models or alter source artifacts.")


# ---------------------------------------------------------------------
# Shared header and pages
# ---------------------------------------------------------------------
st.title("MFDL-Finance")
st.caption("Mathematical Foundations of Distributional Learning for Financial Markets: Regime Detection, Volatility and Risk")
st.markdown(f"<div class='small-muted'>Data root: {root}</div>", unsafe_allow_html=True)

if page == "Project Overview":
    st.subheader("Project Overview")
    total_bytes = sum(f["bytes"] for f in files)
    categories = pd.Series([classify_artifact(f["relative"]) for f in files]).value_counts() if files else pd.Series(dtype=int)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Indexed artifacts", f"{len(files):,}")
    c2.metric("Storage footprint", format_bytes(total_bytes))
    c3.metric("Markets in project", "8", help="Project design specifies eight international markets; this is not a live data validation.")
    c4.metric("Project notebooks", "MFDL_00–MFDL_10")
    st.markdown("### Artifact distribution")
    if len(categories):
        fig = px.pie(names=categories.index, values=categories.values, hole=0.55)
        fig.update_layout(height=380)
        st.plotly_chart(fig, use_container_width=True)
    st.markdown("### Project structure")
    structure = pd.DataFrame([
        ["MFDL_00", "Project Foundation"],
        ["MFDL_01", "Research Foundation"],
        ["MFDL_02", "Project Design"],
        ["MFDL_03", "Financial Data Collection and Preparation"],
        ["MFDL_04", "Empirical Distributional Analysis"],
        ["MFDL_05", "Wasserstein Mathematics and Algorithm Reproduction"],
        ["MFDL_06", "Original Distributional Learning Methodology"],
        ["MFDL_07", "Distributional Regime Detection"],
        ["MFDL_08", "Distributional Volatility Modelling and Forecasting"],
        ["MFDL_09", "Distributional Financial Risk Modelling"],
        ["MFDL_10", "Project Validation, Documentation and Finalization"],
    ], columns=["Notebook", "Project component"])
    show_dataframe(structure, "project_structure", 360)
    st.markdown("### Recently modified artifacts")
    if files:
        recent = sorted(files, key=lambda x: x["modified"], reverse=True)[:15]
        artifact_table(recent)
    st.info("The overview reports files discovered in the selected directory. It does not infer that every analytical section passed validation; consult the original execution logs and validation artifacts.")

elif page == "Market Data Explorer":
    st.subheader("Market Data Explorer")
    record = file_selector(files, "Select a market-data artifact", "market_file", "Market Data")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        parsed, date_col = parse_dates(df)
        market_col = infer_market_col(parsed)
        if market_col:
            st.metric("Distinct markets / assets", int(parsed[market_col].nunique()))
        if date_col and parsed[date_col].notna().any():
            st.caption(f"Date coverage: {parsed[date_col].min().date()} to {parsed[date_col].max().date()}")
        numeric_chart(parsed, "Market data series", date_col)
        st.markdown("### Data preview")
        show_dataframe(df, "market_data_preview")

elif page == "Distributional Analysis":
    st.subheader("Distributional Analysis")
    record = file_selector(files, "Select a distributional-analysis artifact", "dist_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        numeric_chart(df, "Distributional diagnostic")
        nums = numeric_columns(df)
        if nums:
            chosen = st.selectbox("Compare distributions using", nums, key="dist_compare")
            fig = px.box(df, y=chosen, color=infer_market_col(df) if infer_market_col(df) and df[infer_market_col(df)].nunique() <= 20 else None, points="outliers")
            fig.update_layout(height=440)
            st.plotly_chart(fig, use_container_width=True)
        show_dataframe(df, "distributional_artifact")

elif page == "Wasserstein Geometry":
    st.subheader("Wasserstein Geometry")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Wasserstein"]
    record = file_selector(candidates, "Select a Wasserstein / embedding artifact", "wasserstein_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        nums = numeric_columns(df)
        if len(nums) >= 2:
            x = st.selectbox("X coordinate / variable", nums, index=0, key="wass_x")
            y = st.selectbox("Y coordinate / variable", nums, index=1, key="wass_y")
            color_col = infer_market_col(df)
            if color_col and df[color_col].nunique() > 30:
                color_col = None
            fig = px.scatter(df, x=x, y=y, color=color_col, hover_data=list(df.columns[:min(8, len(df.columns))]), title="Distributional geometry / embedding")
            fig.update_layout(height=560)
            st.plotly_chart(fig, use_container_width=True)
            # Heatmap when the selected artifact is a square distance matrix.
            numeric = df[nums].select_dtypes(include=np.number)
            if numeric.shape[0] == numeric.shape[1] and numeric.shape[1] > 1:
                st.markdown("### Matrix view")
                fig2 = px.imshow(numeric, aspect="auto", color_continuous_scale="Viridis", title="Numeric matrix (inspect labels in source table)")
                st.plotly_chart(fig2, use_container_width=True)
        else:
            st.info("This artifact has fewer than two numeric columns; inspect the table below.")
        show_dataframe(df, "wasserstein_artifact")

elif page == "Regime Detection":
    st.subheader("Distributional Regime Detection")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Regimes"]
    record = file_selector(candidates, "Select a regime artifact", "regime_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        regime_col = find_column(df.columns, ["regime", "cluster", "state", "label"])
        parsed, date_col = parse_dates(df)
        market_col = infer_market_col(parsed)
        if regime_col:
            counts = parsed[regime_col].astype(str).value_counts().rename_axis("Regime").reset_index(name="Observations")
            fig = px.bar(counts, x="Regime", y="Observations", title="Regime occupancy in selected artifact")
            st.plotly_chart(fig, use_container_width=True)
            if date_col:
                plot_df = parsed.dropna(subset=[date_col]).sort_values(date_col)
                if market_col and plot_df[market_col].nunique() <= 12:
                    chosen_market = st.selectbox("Market", sorted(plot_df[market_col].dropna().astype(str).unique()), key="regime_market")
                    plot_df = plot_df[plot_df[market_col].astype(str) == chosen_market]
                fig2 = px.scatter(plot_df, x=date_col, y=regime_col, color=regime_col, title="Historical regime assignments")
                fig2.update_traces(marker_size=5)
                fig2.update_layout(height=440)
                st.plotly_chart(fig2, use_container_width=True)
        else:
            numeric_chart(parsed, "Regime diagnostic", date_col)
        show_dataframe(df, "regime_artifact")

elif page == "Volatility Modelling":
    st.subheader("Distributional Volatility Modelling and Forecasting")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Volatility"]
    record = file_selector(candidates, "Select a volatility artifact", "vol_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        parsed, date_col = parse_dates(df)
        numeric_chart(parsed, "Volatility / variance output", date_col)
        show_dataframe(df, "volatility_artifact")

elif page == "Financial Risk":
    st.subheader("Distributional Financial Risk")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Risk"]
    record = file_selector(candidates, "Select a financial-risk artifact", "risk_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        parsed, date_col = parse_dates(df)
        numeric_chart(parsed, "Risk measure / stress output", date_col)
        risk_cols = [c for c in df.columns if any(t in c.lower() for t in ["var", "expected_shortfall", "es", "loss", "drawdown"])]
        if risk_cols:
            st.markdown("### Risk-related fields detected")
            st.write(", ".join(f"`{c}`" for c in risk_cols))
        show_dataframe(df, "risk_artifact")

elif page == "Model Evaluation":
    st.subheader("Model Evaluation and Benchmarking")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Evaluation"]
    record = file_selector(candidates, "Select a model-evaluation artifact", "eval_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        parsed, date_col = parse_dates(df)
        numeric_chart(parsed, "Model evaluation metric", date_col)
        show_dataframe(df, "evaluation_artifact")

elif page == "Robustness Analysis":
    st.subheader("Robustness and Sensitivity Analysis")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Robustness"]
    record = file_selector(candidates, "Select a robustness artifact", "robust_file")
    df = load_selected(record)
    if df is not None:
        st.write(f"**{len(df):,} rows · {len(df.columns):,} columns**")
        parsed, date_col = parse_dates(df)
        numeric_chart(parsed, "Robustness diagnostic", date_col)
        show_dataframe(df, "robustness_artifact")

elif page == "Validation & Reproducibility":
    st.subheader("Project Validation and Reproducibility")
    candidates = [f for f in files if classify_artifact(f["relative"]) == "Validation"]
    if candidates:
        artifact_table(candidates)
        record = file_selector(candidates, "Select a validation / manifest artifact", "validation_file")
        df = load_selected(record)
        if df is not None:
            st.markdown("### Selected validation artifact")
            show_dataframe(df, "validation_artifact")
            # Display compact JSON/text metadata if tabular parsing is not useful.
            if record["suffix"] == ".json":
                with st.expander("Raw JSON"):
                    st.json(json.loads(Path(record["path"]).read_text(encoding="utf-8")))
    else:
        st.info("No files were automatically classified as validation artifacts. Use Artifact Explorer to inspect the full repository.")

elif page == "Artifact Explorer":
    st.subheader("Artifact Explorer")
    st.caption("Browse the supported data artifacts found under the selected project root.")
    categories = ["All"] + sorted({classify_artifact(f["relative"]) for f in files})
    chosen = st.selectbox("Artifact category", categories, key="artifact_category")
    category = None if chosen == "All" else chosen
    artifact_table(files, category=category, limit=1000)
    record = file_selector(files, "Open an artifact", "explorer_file", category)
    if record:
        st.markdown(f"**Selected:** `{record['relative']}`")
        df = load_selected(record)
        if df is not None:
            show_dataframe(df, "selected_artifact")
            st.markdown("### Column information")
            info = pd.DataFrame({
                "Column": df.columns.astype(str),
                "Data type": [str(t) for t in df.dtypes],
                "Non-null": [int(df[c].notna().sum()) for c in df.columns],
                "Missing": [int(df[c].isna().sum()) for c in df.columns],
                "Unique": [int(df[c].nunique(dropna=True)) for c in df.columns],
            })
            show_dataframe(info, "column_profile", 300)

st.divider()
st.caption("MFDL-Finance | Interactive dashboard. All charts and summaries are generated from files available in the selected project directory. Verify interpretation against the originating notebook, artifact metadata and execution logs.")
