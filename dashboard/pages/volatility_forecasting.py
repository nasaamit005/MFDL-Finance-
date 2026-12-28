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
    "Wasserstein one-step forecasts":
        "outputs/section_08_06/tables/wasserstein_one_step_forecasts.csv",
    "Wasserstein model validation":
        "outputs/section_08_06/tables/wasserstein_model_validation_results.csv",
    "Selected Wasserstein models":
        "outputs/section_08_06/tables/calibration_selected_wasserstein_models.csv",
    "Wasserstein feature comparison":
        "outputs/section_08_06/tables/incremental_wasserstein_feature_comparison.csv",
    "Estimated Wasserstein coefficients":
        "outputs/section_08_06/tables/wasserstein_estimated_coefficients.csv",
    "Wasserstein feature diagnostics":
        "outputs/section_08_06/tables/wasserstein_feature_diagnostics.csv",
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


def load_forecast_artifact(relative_path):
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


def prepare_forecast_frame(df):
    if df.empty:
        return df.copy()

    result = df.copy()

    renames = {
        "market": "Market",
        "country": "Market",
        "ticker": "Market",
        "model": "Model",
        "strategy": "Strategy",
    }

    for col in list(result.columns):
        key = str(col).strip().lower()
        if key in renames and col != renames[key]:
            result = result.rename(columns={col: renames[key]})

    date_col = find_column(
        result,
        ["target_date", "forecast_origin", "window_end", "date"]
    )

    if date_col and date_col != "Date":
        result = result.rename(columns={date_col: "Date"})

    if "Date" in result.columns:
        result["Date"] = pd.to_datetime(result["Date"], errors="coerce")

    return result


def calculate_performance_summary(df):
    """Summarise numeric model-performance metrics."""
    if df.empty:
        return pd.DataFrame()

    group_cols = [
        c for c in ["Market", "Model", "Strategy"]
        if c in df.columns
    ]

    numeric = [
        c for c in df.select_dtypes(include=np.number).columns
        if c not in group_cols
    ]

    if not numeric:
        return pd.DataFrame()

    if group_cols:
        return (
            df.groupby(group_cols, dropna=False)[numeric]
            .mean()
            .reset_index()
        )

    return df[numeric].mean().to_frame("Mean").reset_index(
        names="Metric"
    )


def calculate_forecast_error(df, forecast_col, realized_col):
    """Return forecast errors when both source columns exist."""
    if forecast_col not in df.columns or realized_col not in df.columns:
        return pd.DataFrame()

    result = df.copy()
    result["Forecast_Error"] = (
        pd.to_numeric(result[forecast_col], errors="coerce")
        - pd.to_numeric(result[realized_col], errors="coerce")
    )
    result["Absolute_Error"] = result["Forecast_Error"].abs()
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
        key=f"download_{filename}"
    )

    if len(df) > max_rows:
        st.caption(f"Displaying {max_rows:,} of {len(df):,} rows.")


def render_volatility_forecasting():
    st.title("Volatility Forecasting")
    st.caption(
        "Forecast evaluation, model comparison, distributional features "
        "and market-specific volatility forecasting diagnostics."
    )

    st.info(
        "This dashboard reads completed project outputs. "
        "It does not re-estimate, retrain or modify forecasting models."
    )

    loaded = {}
    inventory = []

    for label, relative_path in ARTIFACTS.items():
        path = Path(PROJECT_ROOT) / relative_path
        exists = path.is_file()

        inventory.append({
            "Artifact": label,
            "Status": "Available" if exists else "Not found",
            "Relative path": relative_path
        })

        if exists:
            loaded[label] = prepare_forecast_frame(
                load_forecast_artifact(relative_path)
            )
        else:
            loaded[label] = pd.DataFrame()

    available = {
        name: df for name, df in loaded.items() if not df.empty
    }

    with st.expander("Source artifact inventory", expanded=False):
        st.dataframe(
            pd.DataFrame(inventory),
            width="stretch",
            hide_index=True
        )

    if not available:
        st.error(
            "No forecast artifacts were found. Verify the expected "
            "project output paths."
        )
        return

    performance = loaded["Aggregate forecast performance"]
    forecasts = loaded["Wasserstein one-step forecasts"]
    validation = loaded["Wasserstein model validation"]
    selected = loaded["Selected Wasserstein models"]
    feature_comparison = loaded["Wasserstein feature comparison"]
    coefficients = loaded["Estimated Wasserstein coefficients"]
    diagnostics = loaded["Wasserstein feature diagnostics"]

    # Global page filters
    st.sidebar.markdown("---")
    st.sidebar.subheader("Forecasting filters")

    market_values = set()
    model_values = set()

    for df in available.values():
        if "Market" in df.columns:
            market_values.update(df["Market"].dropna().astype(str))
        if "Model" in df.columns:
            model_values.update(df["Model"].dropna().astype(str))

    market_options = sorted(market_values)
    model_options = sorted(model_values)

    selected_markets = (
        st.sidebar.multiselect(
            "Markets", market_options,
            default=market_options,
            key="volatility_markets"
        )
        if market_options else []
    )

    selected_models = (
        st.sidebar.multiselect(
            "Models", model_options,
            default=model_options,
            key="volatility_models"
        )
        if model_options else []
    )

    def apply_filters(df):
        if df.empty:
            return df.copy()

        result = df.copy()

        if "Market" in result.columns and selected_markets:
            result = result[
                result["Market"].astype(str).isin(selected_markets)
            ]

        if "Model" in result.columns and selected_models:
            result = result[
                result["Model"].astype(str).isin(selected_models)
            ]

        return result.copy()

    performance = apply_filters(performance)
    forecasts = apply_filters(forecasts)
    validation = apply_filters(validation)
    selected = apply_filters(selected)
    feature_comparison = apply_filters(feature_comparison)
    coefficients = apply_filters(coefficients)
    diagnostics = apply_filters(diagnostics)

    # Summary metrics
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Markets selected", f"{len(selected_markets):,}")
    with c2:
        st.metric("Models selected", f"{len(selected_models):,}")
    with c3:
        st.metric("Forecast records", f"{len(forecasts):,}")
    with c4:
        st.metric("Validation records", f"{len(validation):,}")

    st.divider()

    tabs = st.tabs([
        "Performance Overview",
        "Forecast Dynamics",
        "Model Validation",
        "Wasserstein Features",
        "Model Selection",
        "Diagnostics & Data"
    ])

    # 1. Performance overview
    with tabs[0]:
        st.subheader("Aggregate Forecast Performance")

        if not performance.empty:
            _display_table(
                performance, "mfdl_aggregate_forecast_performance.csv"
            )

            numeric = [
                c for c in performance.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Performance metric",
                    numeric,
                    key="vol_performance_metric"
                )

                category = (
                    "Model" if "Model" in performance.columns
                    else "Market" if "Market" in performance.columns
                    else None
                )

                if category:
                    fig = px.bar(
                        performance,
                        x=category,
                        y=metric,
                        color=(
                            "Market" if category == "Model"
                            and "Market" in performance.columns else None
                        ),
                        barmode="group",
                        title=f"{metric} comparison",
                        template="plotly_white"
                    )
                    fig.update_layout(height=470)
                    st.plotly_chart(fig, width="stretch")
        else:
            st.warning("Aggregate forecast performance artifact unavailable.")

        if not feature_comparison.empty:
            st.markdown("#### Incremental Wasserstein Feature Comparison")
            _display_table(
                feature_comparison,
                "mfdl_wasserstein_feature_comparison.csv"
            )

    # 2. Forecast dynamics
    with tabs[1]:
        st.subheader("One-Step Forecast Dynamics")

        if forecasts.empty:
            st.warning("One-step forecast records are unavailable.")
        else:
            date_col = find_column(
                forecasts, ["Date", "target_date", "forecast_origin"]
            )

            value_candidates = [
                "forecast_volatility",
                "forecast_second_moment",
                "realized_squared_return",
                "forecast_error"
            ]

            available_values = [
                c for c in value_candidates if c in forecasts.columns
            ]

            if date_col and available_values:
                metric = st.selectbox(
                    "Forecast series",
                    available_values,
                    key="vol_forecast_series"
                )

                chart_df = forecasts.dropna(subset=[date_col]).sort_values(
                    date_col
                )

                fig = px.line(
                    chart_df,
                    x=date_col,
                    y=metric,
                    color="Market" if "Market" in chart_df.columns else None,
                    line_dash="Model" if "Model" in chart_df.columns else None,
                    title=f"Forecast dynamics: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=500)
                st.plotly_chart(fig, width="stretch")
            else:
                st.info(
                    "A date column and recognised forecast metric are "
                    "required for the time-series chart."
                )

            _display_table(
                forecasts,
                "mfdl_wasserstein_one_step_forecasts.csv"
            )

    # 3. Model validation
    with tabs[2]:
        st.subheader("Model Validation Results")

        if validation.empty:
            st.warning("Model validation artifact unavailable.")
        else:
            _display_table(
                validation, "mfdl_wasserstein_model_validation.csv"
            )

            numeric = [
                c for c in validation.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Validation metric",
                    numeric,
                    key="vol_validation_metric"
                )

                fig = px.bar(
                    validation,
                    x="Model" if "Model" in validation.columns else validation.index,
                    y=metric,
                    color="Market" if "Market" in validation.columns else None,
                    barmode="group",
                    title=f"Model validation: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")

    # 4. Wasserstein features
    with tabs[3]:
        st.subheader("Distributional Feature Analysis")

        if not diagnostics.empty:
            st.markdown("#### Feature Diagnostics")
            _display_table(
                diagnostics, "mfdl_wasserstein_feature_diagnostics.csv"
            )

            metric = find_column(
                diagnostics, ["std", "mean", "quantile_95", "maximum"]
            )
            feature_col = find_column(diagnostics, ["feature"])

            if metric and feature_col:
                fig = px.bar(
                    diagnostics,
                    x=feature_col,
                    y=metric,
                    color="Market" if "Market" in diagnostics.columns else None,
                    title=f"Feature diagnostic: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=450)
                st.plotly_chart(fig, width="stretch")
        else:
            st.warning("Feature diagnostics artifact unavailable.")

        if not coefficients.empty:
            st.markdown("#### Estimated Feature Coefficients")
            _display_table(
                coefficients, "mfdl_wasserstein_coefficients.csv"
            )

        if not feature_comparison.empty:
            st.markdown("#### Incremental Feature Comparison")
            _display_table(
                feature_comparison,
                "mfdl_incremental_feature_comparison.csv"
            )

    # 5. Model selection
    with tabs[4]:
        st.subheader("Calibration-Based Model Selection")

        if not selected.empty:
            _display_table(
                selected, "mfdl_selected_wasserstein_models.csv"
            )

            selected_flag = find_column(
                selected, ["selected_overall", "selected"]
            )

            if selected_flag:
                st.caption(
                    "Selection indicator shown as recorded in the source "
                    "calibration output."
                )
        else:
            st.warning("Selected model artifact unavailable.")

        st.markdown("#### Model selection methodology")
        st.write(
            "Model selection outputs are presented as generated by the "
            "project's calibration procedure. This dashboard does not "
            "reselect models using out-of-sample observations."
        )

    # 6. Diagnostics and data
    with tabs[5]:
        st.subheader("Forecasting Artifact Explorer")

        artifact_names = [
            name for name, df in loaded.items() if not df.empty
        ]

        if artifact_names:
            chosen = st.selectbox(
                "Choose source artifact",
                artifact_names,
                key="vol_artifact_selector"
            )

            df = apply_filters(loaded[chosen])

            st.caption(
                f"Rows: {len(df):,} | Columns: {len(df.columns):,}"
            )
            _display_table(df, "mfdl_forecasting_artifact.csv")
        else:
            st.info("No source artifacts are available.")

    st.divider()
    st.caption(
        "MFDL-Finance | Volatility Forecasting | Read-only dashboard"
    )


def render_page():
    """Compatibility alias for dashboard routing."""
    render_volatility_forecasting()
