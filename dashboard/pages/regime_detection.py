from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard.config import PROJECT_ROOT


PAGE_TITLE = "Regime Detection"

ARTIFACTS = {
    "Market regime detection summary":
        "outputs/section_07_01/tables/market_regime_detection_summary.csv",
    "Regime transition events":
        "outputs/section_07_01/tables/regime_transition_events.csv",
    "Regime dynamics":
        "outputs/section_06_05/tables/regime_dynamics.csv",
    "Wasserstein structural change scores":
        "outputs/section_07_02/tables/wasserstein_structural_change_scores.csv",
    "Regime barycenter characteristics":
        "outputs/section_06_05/tables/regime_barycenter_characteristics.csv",
}


@st.cache_data(show_spinner=False)
def _load_csv(relative_path, modified_time):
    """Read an existing project CSV without modifying it."""
    path = (Path(PROJECT_ROOT) / relative_path).resolve()
    root = Path(PROJECT_ROOT).resolve()

    if root not in path.parents:
        raise ValueError("Artifact path is outside the project directory.")

    if not path.is_file():
        return pd.DataFrame()

    return pd.read_csv(path, low_memory=False)


def load_regime_artifact(relative_path):
    path = Path(PROJECT_ROOT) / relative_path

    if not path.exists():
        return pd.DataFrame()

    try:
        return _load_csv(relative_path, path.stat().st_mtime)
    except Exception as exc:
        st.warning(f"Could not load {relative_path}: {exc}")
        return pd.DataFrame()


def _find_column(df, candidates):
    """Find a column using case-insensitive exact or partial matching."""
    lookup = {str(c).strip().lower(): c for c in df.columns}

    for candidate in candidates:
        if candidate.lower() in lookup:
            return lookup[candidate.lower()]

    for candidate in candidates:
        for normalized, original in lookup.items():
            if candidate.lower() in normalized:
                return original

    return None


def _normalise_market_column(df):
    col = _find_column(
        df, ["market", "country", "ticker", "asset", "symbol"]
    )
    if col is not None and col != "Market":
        return df.rename(columns={col: "Market"})
    return df


def _normalise_regime_column(df):
    col = _find_column(
        df, ["regime", "regime_id", "predicted_regime", "state"]
    )
    if col is not None and col != "Regime":
        return df.rename(columns={col: "Regime"})
    return df


def _prepare_frame(df):
    if df.empty:
        return df.copy()

    result = _normalise_market_column(df.copy())
    result = _normalise_regime_column(result)

    date_col = _find_column(
        result,
        ["window_end", "date", "timestamp", "event_date",
         "forecast_origin", "current_window_end"]
    )

    if date_col is not None and date_col != "Date":
        result = result.rename(columns={date_col: "Date"})

    if "Date" in result.columns:
        result["Date"] = pd.to_datetime(
            result["Date"], errors="coerce"
        )

    return result


def _numeric_columns(df):
    return [
        c for c in df.columns
        if pd.api.types.is_numeric_dtype(df[c])
        and not pd.api.types.is_bool_dtype(df[c])
    ]


def _metric_card(label, value, help_text=None):
    st.metric(label, value, help=help_text)


def _safe_display(df, max_rows=500):
    if df.empty:
        st.info("No records are available in this artifact.")
        return

    st.dataframe(
        df.head(max_rows),
        width="stretch",
        hide_index=True
    )

    if len(df) > max_rows:
        st.caption(
            f"Showing the first {max_rows:,} of {len(df):,} records."
        )

    st.download_button(
        "Download displayed data (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="mfdl_regime_data.csv",
        mime="text/csv",
        key=f"download_{id(df)}"
    )


def calculate_regime_summary(df):
    """Produce observation counts and shares for detected regimes."""
    if df.empty or "Regime" not in df.columns:
        return pd.DataFrame()

    working = df.dropna(subset=["Regime"]).copy()

    if "Market" in working.columns:
        summary = (
            working.groupby(["Market", "Regime"], dropna=False)
            .size()
            .reset_index(name="Observations")
        )
        summary["Share (%)"] = (
            summary["Observations"]
            / summary.groupby("Market")["Observations"].transform("sum")
            * 100
        )
    else:
        summary = (
            working.groupby("Regime", dropna=False)
            .size()
            .reset_index(name="Observations")
        )
        summary["Share (%)"] = (
            summary["Observations"] / summary["Observations"].sum() * 100
        )

    return summary


def calculate_transition_summary(df):
    """Summarise transitions when previous/current regime fields exist."""
    if df.empty:
        return pd.DataFrame()

    previous = _find_column(
        df, ["previous_regime", "origin_regime", "from_regime"]
    )
    current = _find_column(
        df, ["regime", "current_regime", "to_regime", "new_regime"]
    )

    if previous is None or current is None:
        return pd.DataFrame()

    group_cols = []
    if "Market" in df.columns:
        group_cols.append("Market")

    group_cols += [previous, current]

    return (
        df.groupby(group_cols, dropna=False)
        .size()
        .reset_index(name="Transition count")
        .sort_values("Transition count", ascending=False)
    )


def render_regime_detection():
    st.title("Regime Detection")
    st.caption(
        "Distributional market-state identification, regime occupancy, "
        "transition behaviour and Wasserstein structural-change diagnostics."
    )

    st.info(
        "This page presents the existing analytical outputs. "
        "It does not retrain regime models or alter project artifacts."
    )

    loaded = {}
    inventory = []

    for label, relative_path in ARTIFACTS.items():
        path = Path(PROJECT_ROOT) / relative_path
        exists = path.is_file()

        inventory.append({
            "Artifact": label,
            "Availability": "Available" if exists else "Not found",
            "Relative path": relative_path
        })

        if exists:
            loaded[label] = _prepare_frame(
                load_regime_artifact(relative_path)
            )
        else:
            loaded[label] = pd.DataFrame()

    available = {
        label: df for label, df in loaded.items() if not df.empty
    }

    with st.expander("Artifact availability and provenance", expanded=False):
        st.dataframe(
            pd.DataFrame(inventory),
            width="stretch",
            hide_index=True
        )

    if not available:
        st.error(
            "No regime-detection artifacts were found. "
            "Verify the project output paths."
        )
        return

    summary_df = loaded["Market regime detection summary"]
    transition_df = loaded["Regime transition events"]
    dynamics_df = loaded["Regime dynamics"]
    structural_df = loaded["Wasserstein structural change scores"]
    barycenter_df = loaded["Regime barycenter characteristics"]

    # ---------------------------------------------------------------
    # Global page filters
    # ---------------------------------------------------------------

    st.sidebar.markdown("---")
    st.sidebar.subheader("Regime page filters")

    market_values = set()

    for df in available.values():
        if "Market" in df.columns:
            market_values.update(
                df["Market"].dropna().astype(str).unique().tolist()
            )

    market_options = sorted(market_values)

    if market_options:
        selected_markets = st.sidebar.multiselect(
            "Markets",
            market_options,
            default=market_options,
            key="regime_market_filter"
        )
    else:
        selected_markets = []

    def filter_market(df):
        if df.empty or "Market" not in df.columns or not selected_markets:
            return df.copy()
        return df[df["Market"].astype(str).isin(selected_markets)].copy()

    summary_df = filter_market(summary_df)
    transition_df = filter_market(transition_df)
    dynamics_df = filter_market(dynamics_df)
    structural_df = filter_market(structural_df)

    # ---------------------------------------------------------------
    # Executive metrics
    # ---------------------------------------------------------------

    regime_col = _find_column(
        summary_df, ["regime", "regime_id", "state"]
    )
    regime_count = (
        summary_df[regime_col].nunique()
        if not summary_df.empty and regime_col is not None
        else (
            dynamics_df["Regime"].nunique()
            if "Regime" in dynamics_df.columns else 0
        )
    )

    market_count = len(selected_markets) if selected_markets else len(market_options)

    transition_count = len(transition_df)
    structural_count = len(structural_df)

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        _metric_card("Markets in filter", f"{market_count:,}")
    with c2:
        _metric_card("Detected regime labels", f"{regime_count:,}")
    with c3:
        _metric_card("Transition records", f"{transition_count:,}")
    with c4:
        _metric_card("Structural-change records", f"{structural_count:,}")

    st.divider()

    # ---------------------------------------------------------------
    # Tabs
    # ---------------------------------------------------------------

    tabs = st.tabs([
        "Regime Overview",
        "Regime Occupancy",
        "Transition Analysis",
        "Structural Change",
        "Barycenter Characteristics",
        "Underlying Data"
    ])

    # ---------------------------------------------------------------
    # 1. Overview
    # ---------------------------------------------------------------

    with tabs[0]:
        st.subheader("Regime Detection Summary")

        if not summary_df.empty:
            _safe_display(summary_df)

            numeric = _numeric_columns(summary_df)

            if numeric:
                metric = st.selectbox(
                    "Summary metric",
                    numeric,
                    key="regime_summary_metric"
                )

                plot_df = summary_df.copy()
                category = (
                    "Market" if "Market" in plot_df.columns
                    else regime_col
                )

                if category is not None:
                    fig = px.bar(
                        plot_df,
                        x=category,
                        y=metric,
                        color="Regime" if "Regime" in plot_df.columns else None,
                        barmode="group",
                        title=f"{metric} by {category}",
                        template="plotly_white"
                    )
                    fig.update_layout(
                        height=460,
                        legend_title_text="Regime"
                    )
                    st.plotly_chart(fig, width="stretch")
        else:
            st.warning(
                "The market regime detection summary artifact is unavailable."
            )

        st.markdown("#### Interpretation")
        st.write(
            "Regime labels represent distinct market states identified by "
            "the underlying analytical procedure. Their numerical identifiers "
            "should not be interpreted as an ordinal ranking unless the "
            "methodology explicitly establishes such an ordering."
        )

        st.caption(
            "The project contains an earlier market-clustering stage and "
            "a subsequent three-regime detection stage. Cluster identifiers "
            "and later regime identifiers are different analytical objects."
        )

    # ---------------------------------------------------------------
    # 2. Occupancy
    # ---------------------------------------------------------------

    with tabs[1]:
        st.subheader("Regime Occupancy and Distribution")

        occupancy_source = (
            dynamics_df if not dynamics_df.empty else summary_df
        )

        occupancy = calculate_regime_summary(occupancy_source)

        if not occupancy.empty:
            _safe_display(occupancy)

            if "Market" in occupancy.columns:
                fig = px.bar(
                    occupancy,
                    x="Market",
                    y="Share (%)",
                    color="Regime",
                    barmode="stack",
                    title="Regime occupancy by market",
                    template="plotly_white"
                )
                fig.update_layout(height=480, yaxis_title="Share (%)")
                st.plotly_chart(fig, width="stretch")

                fig2 = px.density_heatmap(
                    occupancy,
                    x="Market",
                    y="Regime",
                    z="Share (%)",
                    histfunc="avg",
                    color_continuous_scale="Viridis",
                    title="Regime occupancy heatmap",
                    template="plotly_white"
                )
                fig2.update_layout(height=420)
                st.plotly_chart(fig2, width="stretch")
            else:
                fig = px.bar(
                    occupancy,
                    x="Regime",
                    y="Share (%)",
                    title="Regime occupancy",
                    template="plotly_white"
                )
                st.plotly_chart(fig, width="stretch")
        else:
            st.warning(
                "No suitable regime identifier was found in the available "
                "occupancy artifacts."
            )

    # ---------------------------------------------------------------
    # 3. Transition analysis
    # ---------------------------------------------------------------

    with tabs[2]:
        st.subheader("Regime Transition Analysis")

        transition_summary = calculate_transition_summary(transition_df)

        if not transition_summary.empty:
            _safe_display(transition_summary)

            previous = _find_column(
                transition_summary,
                ["previous_regime", "origin_regime", "from_regime"]
            )
            current = _find_column(
                transition_summary,
                ["regime", "current_regime", "to_regime", "new_regime"]
            )

            if previous and current:
                matrix = transition_summary.pivot_table(
                    index=previous,
                    columns=current,
                    values="Transition count",
                    aggfunc="sum",
                    fill_value=0
                )

                fig = px.imshow(
                    matrix,
                    text_auto=True,
                    aspect="auto",
                    color_continuous_scale="Blues",
                    title="Observed regime transition counts",
                    labels={
                        "x": "Destination regime",
                        "y": "Origin regime",
                        "color": "Transitions"
                    }
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")
        elif not transition_df.empty:
            st.warning(
                "Transition records are available, but recognised "
                "origin/destination regime columns were not found."
            )
            _safe_display(transition_df)
        else:
            st.warning("No regime transition event records are available.")

    # ---------------------------------------------------------------
    # 4. Structural change
    # ---------------------------------------------------------------

    with tabs[3]:
        st.subheader("Wasserstein Structural-Change Diagnostics")

        if not structural_df.empty:
            _safe_display(structural_df)

            score_col = _find_column(
                structural_df,
                ["change_score", "single_window_score", "excess_change"]
            )
            date_col = _find_column(
                structural_df, ["Date", "window_end"]
            )

            if score_col:
                chart_df = structural_df.copy()

                if date_col:
                    chart_df = chart_df.dropna(subset=[date_col])
                    chart_df = chart_df.sort_values(date_col)

                if "Market" in chart_df.columns:
                    fig = px.line(
                        chart_df,
                        x=date_col if date_col else chart_df.index,
                        y=score_col,
                        color="Market",
                        title=f"Wasserstein structural-change score: {score_col}",
                        template="plotly_white"
                    )
                else:
                    fig = px.line(
                        chart_df,
                        x=date_col if date_col else chart_df.index,
                        y=score_col,
                        title=f"Wasserstein structural-change score: {score_col}",
                        template="plotly_white"
                    )

                threshold_col = _find_column(
                    chart_df, ["threshold", "baseline_threshold"]
                )

                if threshold_col:
                    threshold_values = pd.to_numeric(
                        chart_df[threshold_col], errors="coerce"
                    ).dropna()

                    if not threshold_values.empty:
                        fig.add_hline(
                            y=float(threshold_values.median()),
                            line_dash="dash",
                            annotation_text="Median reported threshold"
                        )

                fig.update_layout(height=480)
                st.plotly_chart(fig, width="stretch")
            else:
                st.info(
                    "No recognised change-score column was found for plotting."
                )
        else:
            st.warning(
                "Wasserstein structural-change score artifact is unavailable."
            )

    # ---------------------------------------------------------------
    # 5. Barycenter characteristics
    # ---------------------------------------------------------------

    with tabs[4]:
        st.subheader("Regime Barycenter Characteristics")

        if not barycenter_df.empty:
            _safe_display(barycenter_df)

            numeric = _numeric_columns(barycenter_df)

            preferred = [
                c for c in numeric
                if c in [
                    "annualized_dispersion",
                    "daily_dispersion",
                    "mean_quantile",
                    "quantile_range",
                    "lower_quantile",
                    "upper_quantile"
                ]
            ]

            metric_options = preferred if preferred else numeric

            if metric_options:
                metric = st.selectbox(
                    "Barycenter characteristic",
                    metric_options,
                    key="barycenter_characteristic"
                )

                regime = _find_column(
                    barycenter_df, ["regime", "regime_id"]
                )

                if regime:
                    fig = px.bar(
                        barycenter_df,
                        x=regime,
                        y=metric,
                        color=regime,
                        title=f"{metric} across detected regimes",
                        template="plotly_white"
                    )
                    fig.update_layout(height=430, showlegend=False)
                    st.plotly_chart(fig, width="stretch")
        else:
            st.warning(
                "Regime barycenter characteristics are unavailable."
            )

    # ---------------------------------------------------------------
    # 6. Underlying data
    # ---------------------------------------------------------------

    with tabs[5]:
        st.subheader("Source Artifact Explorer")

        artifact_names = [
            name for name, df in loaded.items() if not df.empty
        ]

        if artifact_names:
            selected_artifact = st.selectbox(
                "Select analytical artifact",
                artifact_names,
                key="regime_artifact_selector"
            )

            selected_data = loaded[selected_artifact]

            st.caption(
                f"Rows: {len(selected_data):,} | "
                f"Columns: {len(selected_data.columns):,}"
            )

            _safe_display(selected_data)
        else:
            st.info("No source artifacts are available.")

    st.divider()
    st.caption(
        "MFDL-Finance | Regime Detection | Read-only analytical dashboard"
    )


def render_page():
    """Compatibility alias for dashboard page routing."""
    render_regime_detection()
