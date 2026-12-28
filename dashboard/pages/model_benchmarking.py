from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard.config import PROJECT_ROOT


ARTIFACTS = {
    "Aggregate forecast performance":
        "outputs/section_08_05/tables/aggregate_forecast_performance.csv",

    "Wasserstein model validation":
        "outputs/section_08_06/tables/wasserstein_model_validation_results.csv",

    "Selected Wasserstein models":
        "outputs/section_08_06/tables/calibration_selected_wasserstein_models.csv",

    "Incremental Wasserstein feature comparison":
        "outputs/section_08_06/tables/incremental_wasserstein_feature_comparison.csv",

    "Wasserstein feature comparisons":
        "outputs/section_08_08/tables/wasserstein_feature_comparisons.csv",

    "Wasserstein feature summary":
        "outputs/section_08_08/tables/wasserstein_feature_summary.csv",

    "Wasserstein feature robustness":
        "outputs/section_08_09/tables/wasserstein_feature_robustness.csv",

    "Wasserstein subperiod stability":
        "outputs/section_08_09/tables/wasserstein_subperiod_stability.csv",

    "Integrated Wasserstein contributions":
        "outputs/section_08_10/tables/integrated_wasserstein_contributions.csv",

    "Aggregate Wasserstein comparison":
        "outputs/section_09_06/tables/aggregate_wasserstein_comparison.csv",

    "Aggregate tail Wasserstein comparison":
        "outputs/section_09_06/tables/aggregate_tail_wasserstein.csv",

    "Copula model comparison":
        "outputs/section_09_14/tables/copula_model_comparison.csv",
}


@st.cache_data(show_spinner=False)
def _read_csv(relative_path, modified_time):
    root = Path(PROJECT_ROOT).resolve()
    path = (root / relative_path).resolve()

    if root not in path.parents:
        raise ValueError("Artifact path is outside the project directory.")

    if not path.is_file():
        return pd.DataFrame()

    return pd.read_csv(path, low_memory=False)


def load_benchmark_artifact(relative_path):
    path = Path(PROJECT_ROOT) / relative_path

    if not path.is_file():
        return pd.DataFrame()

    try:
        return _read_csv(relative_path, path.stat().st_mtime)
    except Exception as exc:
        st.warning(f"Could not load {relative_path}: {exc}")
        return pd.DataFrame()


def find_column(df, candidates):
    lookup = {str(c).strip().lower(): c for c in df.columns}

    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]

    for candidate in candidates:
        for normalized, original in lookup.items():
            if candidate.lower() in normalized:
                return original

    return None


def prepare_benchmark_frame(df):
    if df.empty:
        return df.copy()

    result = df.copy()

    aliases = {
        "market": "Market",
        "country": "Market",
        "ticker": "Market",
        "model": "Model",
        "strategy": "Strategy",
        "candidate": "Candidate",
        "reference": "Reference",
        "benchmark": "Benchmark",
    }

    rename_map = {}
    for col in result.columns:
        key = str(col).strip().lower()
        if key in aliases and col != aliases[key]:
            rename_map[col] = aliases[key]

    if rename_map:
        result = result.rename(columns=rename_map)

    for col in result.columns:
        if result[col].dtype == object:
            # Preserve model names and categorical values; convert only
            # strings that are consistently numeric.
            converted = pd.to_numeric(result[col], errors="coerce")
            non_missing = result[col].notna().sum()
            if non_missing and converted.notna().sum() == non_missing:
                result[col] = converted

    return result


def calculate_benchmark_summary(df, group_columns=None):
    """Calculate mean numeric performance metrics for selected groups."""
    if df.empty:
        return pd.DataFrame()

    group_columns = group_columns or [
        c for c in ["Model", "Strategy", "Market"]
        if c in df.columns
    ]

    group_columns = [
        c for c in group_columns if c in df.columns
    ]

    numeric_columns = [
        c for c in df.select_dtypes(include=np.number).columns
        if c not in group_columns
    ]

    if not numeric_columns:
        return pd.DataFrame()

    if group_columns:
        return (
            df.groupby(group_columns, dropna=False)[numeric_columns]
            .mean()
            .reset_index()
        )

    return df[numeric_columns].mean().to_frame("Mean").reset_index(
        names="Metric"
    )


def calculate_relative_improvement(
    model_values,
    benchmark_values,
    lower_is_better=True
):
    """Calculate percentage improvement relative to a benchmark."""
    model_values = np.asarray(model_values, dtype=float)
    benchmark_values = np.asarray(benchmark_values, dtype=float)

    if model_values.shape != benchmark_values.shape:
        raise ValueError("Model and benchmark arrays must have equal shapes.")

    if lower_is_better:
        denominator = np.abs(benchmark_values)
        numerator = benchmark_values - model_values
    else:
        denominator = np.abs(benchmark_values)
        numerator = model_values - benchmark_values

    result = np.full(model_values.shape, np.nan, dtype=float)
    valid = np.isfinite(model_values) & np.isfinite(benchmark_values)
    valid &= denominator > 0

    result[valid] = 100.0 * numerator[valid] / denominator[valid]
    return result


def _display_table(df, filename, max_rows=500):
    if df.empty:
        st.info("No records available.")
        return

    st.dataframe(
        df.head(max_rows),
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "Download CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=filename,
        mime="text/csv",
        key=f"benchmark_download_{filename}"
    )

    if len(df) > max_rows:
        st.caption(f"Displaying {max_rows:,} of {len(df):,} rows.")


def _apply_filters(df, markets, models, strategies):
    if df.empty:
        return df.copy()

    result = df.copy()

    if "Market" in result.columns and markets:
        result = result[
            result["Market"].astype(str).isin(markets)
        ]

    if "Model" in result.columns and models:
        result = result[
            result["Model"].astype(str).isin(models)
        ]

    if "Strategy" in result.columns and strategies:
        result = result[
            result["Strategy"].astype(str).isin(strategies)
        ]

    return result.copy()


def _metric_direction(metric):
    """Infer conventional direction for common forecast-loss metrics."""
    lower = metric.lower()

    lower_is_better_terms = (
        "mse", "rmse", "mae", "qlike", "loss",
        "error", "distance", "brier", "aic", "bic"
    )

    higher_is_better_terms = (
        "accuracy", "r2", "r_squared", "log_score",
        "log_likelihood", "auc"
    )

    if any(term in lower for term in lower_is_better_terms):
        return "Lower is better"

    if any(term in lower for term in higher_is_better_terms):
        return "Higher is better"

    return "Direction depends on metric definition"


def render_model_benchmarking():
    st.title("Model Benchmarking")
    st.caption(
        "Comparative evaluation of volatility forecasts, "
        "Wasserstein-based features, model robustness and copula specifications."
    )

    st.info(
        "This page analyses previously generated project evaluation outputs. "
        "It does not retrain models, alter forecasts or recompute statistical tests."
    )

    # 1. Artifact inventory and controlled loading
    inventory = []
    loaded = {}

    for label, relative_path in ARTIFACTS.items():
        path = Path(PROJECT_ROOT) / relative_path
        exists = path.is_file()
        size_mb = path.stat().st_size / (1024 * 1024) if exists else 0

        inventory.append({
            "Artifact": label,
            "Status": "Available" if exists else "Not found",
            "Size (MB)": round(size_mb, 2),
            "Relative path": relative_path
        })

        # Benchmark tables should be compact. Do not automatically load
        # unexpectedly large files.
        if exists and size_mb <= 30:
            loaded[label] = prepare_benchmark_frame(
                load_benchmark_artifact(relative_path)
            )
        else:
            loaded[label] = pd.DataFrame()

    with st.expander("Benchmark artifact inventory", expanded=False):
        st.dataframe(
            pd.DataFrame(inventory),
            width="stretch",
            hide_index=True
        )

    available = {
        name: df for name, df in loaded.items() if not df.empty
    }

    if not available:
        st.error(
            "No eligible benchmarking artifacts were found. "
            "Check the project output paths."
        )
        return

    # 2. Global filters
    st.sidebar.markdown("---")
    st.sidebar.subheader("Benchmark filters")

    market_values = set()
    model_values = set()
    strategy_values = set()

    for df in available.values():
        if "Market" in df.columns:
            market_values.update(df["Market"].dropna().astype(str))
        if "Model" in df.columns:
            model_values.update(df["Model"].dropna().astype(str))
        if "Strategy" in df.columns:
            strategy_values.update(df["Strategy"].dropna().astype(str))

    market_options = sorted(market_values)
    model_options = sorted(model_values)
    strategy_options = sorted(strategy_values)

    markets = (
        st.sidebar.multiselect(
            "Markets",
            market_options,
            default=market_options,
            key="benchmark_markets"
        )
        if market_options else []
    )

    models = (
        st.sidebar.multiselect(
            "Models",
            model_options,
            default=model_options,
            key="benchmark_models"
        )
        if model_options else []
    )

    strategies = (
        st.sidebar.multiselect(
            "Strategies",
            strategy_options,
            default=strategy_options,
            key="benchmark_strategies"
        )
        if strategy_options else []
    )

    filtered = {
        name: _apply_filters(df, markets, models, strategies)
        for name, df in available.items()
    }

    # 3. Main benchmark datasets
    forecast = filtered["Aggregate forecast performance"]
    validation = filtered["Wasserstein model validation"]
    selected = filtered["Selected Wasserstein models"]
    incremental = filtered["Incremental Wasserstein feature comparison"]
    feature_comparison = filtered["Wasserstein feature comparisons"]
    feature_summary = filtered["Wasserstein feature summary"]
    robustness = filtered["Wasserstein feature robustness"]
    stability = filtered["Wasserstein subperiod stability"]
    contributions = filtered["Integrated Wasserstein contributions"]
    wasserstein = filtered["Aggregate Wasserstein comparison"]
    tail_wasserstein = filtered["Aggregate tail Wasserstein comparison"]
    copula = filtered["Copula model comparison"]

    # 4. KPI summary
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Markets selected", f"{len(markets):,}")

    with c2:
        st.metric("Models selected", f"{len(models):,}")

    with c3:
        st.metric("Strategies selected", f"{len(strategies):,}")

    with c4:
        st.metric("Available evaluation tables", f"{len(available):,}")

    st.divider()

    tabs = st.tabs([
        "Performance Overview",
        "Forecast Validation",
        "Wasserstein Features",
        "Robustness & Stability",
        "Distributional Distances",
        "Copula Comparison",
        "Benchmark Data Centre"
    ])

    # 5. Forecast performance
    with tabs[0]:
        st.subheader("Aggregate Forecast Performance")

        if forecast.empty:
            st.warning("Aggregate forecast performance is unavailable.")
        else:
            _display_table(
                forecast,
                "mfdl_aggregate_forecast_performance.csv"
            )

            numeric = [
                c for c in forecast.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Performance metric",
                    numeric,
                    key="forecast_benchmark_metric"
                )

                direction = _metric_direction(metric)
                st.caption(f"Metric interpretation: {direction}")

                x_col = (
                    "Model" if "Model" in forecast.columns
                    else forecast.columns[0]
                )

                fig = px.bar(
                    forecast,
                    x=x_col,
                    y=metric,
                    color="Market" if "Market" in forecast.columns else None,
                    barmode="group",
                    title=f"Forecast performance: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=480)
                st.plotly_chart(fig, width="stretch")

                if "Model" in forecast.columns:
                    summary = calculate_benchmark_summary(
                        forecast, ["Model"]
                    )
                    if not summary.empty:
                        st.markdown("#### Model-level aggregate summary")
                        _display_table(
                            summary,
                            "mfdl_model_performance_summary.csv"
                        )

    # 6. Model validation
    with tabs[1]:
        st.subheader("Wasserstein Model Validation")

        if validation.empty:
            st.warning("Wasserstein model validation results are unavailable.")
        else:
            _display_table(
                validation,
                "mfdl_wasserstein_model_validation.csv"
            )

            numeric = [
                c for c in validation.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Validation metric",
                    numeric,
                    key="validation_benchmark_metric"
                )

                st.caption(
                    f"Metric interpretation: {_metric_direction(metric)}"
                )

                fig = px.bar(
                    validation,
                    x="Model" if "Model" in validation.columns else validation.index,
                    y=metric,
                    color="Market" if "Market" in validation.columns else None,
                    barmode="group",
                    title=f"Wasserstein validation: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")

        if not selected.empty:
            st.markdown("#### Calibration-selected Wasserstein models")
            _display_table(
                selected,
                "mfdl_selected_wasserstein_models.csv"
            )

    # 7. Incremental features
    with tabs[2]:
        st.subheader("Incremental Wasserstein Feature Evaluation")

        if incremental.empty and feature_comparison.empty and contributions.empty:
            st.warning("Wasserstein feature comparison artifacts are unavailable.")
        else:
            sources = {
                "Incremental feature comparison": incremental,
                "Feature comparisons": feature_comparison,
                "Integrated contributions": contributions,
            }

            source_name = st.selectbox(
                "Select comparison dataset",
                [name for name, df in sources.items() if not df.empty],
                key="feature_comparison_source"
            )

            source_df = sources[source_name]
            _display_table(
                source_df,
                "mfdl_wasserstein_feature_comparison.csv"
            )

            numeric = [
                c for c in source_df.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                preferred = [
                    c for c in numeric
                    if any(term in c.lower() for term in [
                        "improvement", "difference", "mse", "qlike",
                        "p_value", "adjusted"
                    ])
                ]

                metric_options = preferred or numeric

                metric = st.selectbox(
                    "Comparison measure",
                    metric_options,
                    key="feature_comparison_metric"
                )

                category = (
                    "Candidate" if "Candidate" in source_df.columns
                    else "Strategy" if "Strategy" in source_df.columns
                    else source_df.columns[0]
                )

                fig = px.bar(
                    source_df,
                    x=category,
                    y=metric,
                    color="Market" if "Market" in source_df.columns else None,
                    title=f"{source_name}: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=460)
                st.plotly_chart(fig, width="stretch")

            if not feature_summary.empty:
                st.markdown("#### Aggregate feature summary")
                _display_table(
                    feature_summary,
                    "mfdl_wasserstein_feature_summary.csv"
                )

    # 8. Robustness and stability
    with tabs[3]:
        st.subheader("Robustness and Subperiod Stability")

        left, right = st.columns(2)

        with left:
            st.markdown("#### Feature robustness")
            if robustness.empty:
                st.info("Feature robustness table unavailable.")
            else:
                _display_table(
                    robustness,
                    "mfdl_feature_robustness.csv"
                )

        with right:
            st.markdown("#### Subperiod stability")
            if stability.empty:
                st.info("Subperiod stability table unavailable.")
            else:
                _display_table(
                    stability,
                    "mfdl_subperiod_stability.csv"
                )

        if not robustness.empty:
            metric = find_column(
                robustness,
                ["fraction_markets_better", "markets_better",
                 "mean_difference", "median_difference"]
            )

            category = find_column(
                robustness, ["candidate", "family", "reference"]
            )

            if metric and category:
                fig = px.bar(
                    robustness,
                    x=category,
                    y=metric,
                    color="Reference" if "Reference" in robustness.columns else None,
                    title=f"Robustness diagnostic: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=450)
                st.plotly_chart(fig, width="stretch")

    # 9. Distributional distances
    with tabs[4]:
        st.subheader("Distributional Distance Benchmarking")

        if wasserstein.empty and tail_wasserstein.empty:
            st.warning("Aggregate Wasserstein comparison tables unavailable.")
        else:
            if not wasserstein.empty:
                st.markdown("#### Aggregate Wasserstein comparison")
                _display_table(
                    wasserstein,
                    "mfdl_aggregate_wasserstein_comparison.csv"
                )

                distance_cols = [
                    c for c in wasserstein.select_dtypes(include=np.number)
                    .columns
                    if "w1" in c.lower() or "w2" in c.lower()
                ]

                if distance_cols:
                    metric = st.selectbox(
                        "Distance measure",
                        distance_cols,
                        key="aggregate_wasserstein_metric"
                    )

                    fig = px.bar(
                        wasserstein,
                        x="Model" if "Model" in wasserstein.columns else wasserstein.index,
                        y=metric,
                        color="Strategy" if "Strategy" in wasserstein.columns else None,
                        barmode="group",
                        title=f"Aggregate distributional distance: {metric}",
                        template="plotly_white"
                    )
                    fig.update_layout(height=470)
                    st.plotly_chart(fig, width="stretch")

            if not tail_wasserstein.empty:
                st.markdown("#### Tail Wasserstein comparison")
                _display_table(
                    tail_wasserstein,
                    "mfdl_aggregate_tail_wasserstein.csv"
                )

    # 10. Copula model comparison
    with tabs[5]:
        st.subheader("Copula Model Comparison")

        if copula.empty:
            st.warning("Copula model comparison artifact unavailable.")
        else:
            _display_table(
                copula,
                "mfdl_copula_model_comparison.csv"
            )

            numeric = [
                c for c in copula.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Copula evaluation metric",
                    numeric,
                    key="copula_benchmark_metric"
                )

                x_col = (
                    "Model" if "Model" in copula.columns
                    else copula.columns[0]
                )

                fig = px.bar(
                    copula,
                    x=x_col,
                    y=metric,
                    color="Market" if "Market" in copula.columns else None,
                    barmode="group",
                    title=f"Copula comparison: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")

    # 11. Benchmark data centre
    with tabs[6]:
        st.subheader("Benchmark Data Centre")

        dataset_names = [
            name for name, df in filtered.items()
            if not df.empty
        ]

        if dataset_names:
            selected_name = st.selectbox(
                "Select evaluation artifact",
                dataset_names,
                key="benchmark_artifact_selector"
            )

            selected_df = filtered[selected_name]

            st.caption(
                f"Rows: {len(selected_df):,} | "
                f"Columns: {len(selected_df.columns):,}"
            )

            _display_table(
                selected_df,
                "mfdl_benchmark_evaluation_artifact.csv"
            )

    st.divider()
    st.caption(
        "MFDL-Finance | Model Benchmarking | Read-only evaluation dashboard"
    )


def render_page():
    """Compatibility alias for dashboard navigation."""
    render_model_benchmarking()
