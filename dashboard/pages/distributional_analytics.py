
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from dashboard.data import load_core_returns
from dashboard.components.filters import apply_return_filters
from dashboard.components.charts import render_chart


# =============================================================================
# EMPIRICAL DISTRIBUTION FUNCTIONS
# =============================================================================

def build_empirical_cdf(values):
    """
    Construct an empirical cumulative distribution function.

    F_n(x) = (1/n) sum I(X_i <= x)
    """

    values = pd.Series(values, dtype="float64")
    values = values.replace([np.inf, -np.inf], np.nan).dropna()

    if values.empty:
        return pd.DataFrame(columns=["Return", "Empirical Probability"])

    sorted_values = np.sort(values.to_numpy())
    n = len(sorted_values)

    probabilities = np.arange(1, n + 1) / n

    return pd.DataFrame({
        "Return": sorted_values,
        "Empirical Probability": probabilities
    })


def calculate_distribution_summary(frame, return_column):
    """Calculate market-level empirical distribution statistics."""

    results = []

    for market, group in frame.groupby("Country"):

        values = pd.to_numeric(
            group[return_column], errors="coerce"
        )

        values = values.replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if values.empty:
            continue

        results.append({
            "Market": market,
            "Observations": len(values),
            "Mean": values.mean(),
            "Median": values.median(),
            "Standard Deviation": values.std(),
            "Minimum": values.min(),
            "Maximum": values.max(),
            "Skewness": values.skew(),
            "Excess Kurtosis": values.kurt(),
            "Q01": values.quantile(0.01),
            "Q05": values.quantile(0.05),
            "Q10": values.quantile(0.10),
            "Q25": values.quantile(0.25),
            "Q50": values.quantile(0.50),
            "Q75": values.quantile(0.75),
            "Q90": values.quantile(0.90),
            "Q95": values.quantile(0.95),
            "Q99": values.quantile(0.99),
            "Negative Return Probability": (values < 0).mean(),
            "Positive Return Probability": (values > 0).mean(),
            "Zero Return Probability": (values == 0).mean(),
            "Lower 5% Tail Mean": values[values <= values.quantile(0.05)].mean(),
            "Upper 5% Tail Mean": values[values >= values.quantile(0.95)].mean()
        })

    return pd.DataFrame(results)


def calculate_tail_probabilities(frame, return_column, thresholds):
    """
    Calculate empirical probabilities of returns below and above
    specified thresholds.
    """

    results = []

    for market, group in frame.groupby("Country"):

        values = pd.to_numeric(
            group[return_column], errors="coerce"
        )

        values = values.replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if values.empty:
            continue

        for threshold in thresholds:

            results.append({
                "Market": market,
                "Threshold": threshold,
                "Lower Tail Probability": (values <= threshold).mean(),
                "Upper Tail Probability": (values >= threshold).mean()
            })

    return pd.DataFrame(results)


def calculate_quantile_profiles(frame, return_column, probabilities):
    """Calculate empirical quantile profiles for each market."""

    results = []

    for market, group in frame.groupby("Country"):

        values = pd.to_numeric(
            group[return_column], errors="coerce"
        )

        values = values.replace(
            [np.inf, -np.inf], np.nan
        ).dropna()

        if values.empty:
            continue

        for probability in probabilities:

            results.append({
                "Market": market,
                "Quantile Probability": probability,
                "Empirical Quantile": values.quantile(probability)
            })

    return pd.DataFrame(results)


def calculate_standardized_returns(frame, return_column):
    """
    Standardize returns separately within each market.

    This is used only for distributional shape comparisons.
    """

    result = frame.copy()

    result["Standardized Return"] = np.nan

    for market, group in result.groupby("Country"):

        values = pd.to_numeric(
            group[return_column], errors="coerce"
        )

        mean = values.mean()
        std = values.std()

        if pd.isna(std) or std <= 0:
            continue

        result.loc[group.index, "Standardized Return"] = (
            values - mean
        ) / std

    return result


# =============================================================================
# DISTRIBUTIONAL ANALYTICS PAGE
# =============================================================================

def render_distributional_analytics():

    st.title("Distributional Analytics")

    st.markdown(
        """
        Examine the empirical probability distributions of global financial
        market returns. This page evaluates distributional shape, quantiles,
        tail probabilities and cross-market heterogeneity.
        """
    )

    # -------------------------------------------------------------------------
    # Load source data
    # -------------------------------------------------------------------------

    try:
        source = load_core_returns()
    except Exception as exc:
        st.error(f"Unable to load core returns: {exc}")
        st.stop()

    if source is None or source.empty:
        st.error("The processed returns dataset is empty.")
        st.stop()

    required = {
        "Date", "Country", "Simple_Return", "Log_Return"
    }

    missing = required.difference(source.columns)

    if missing:
        st.error(f"Missing required columns: {sorted(missing)}")
        st.stop()

    source = source.copy()
    source["Date"] = pd.to_datetime(
        source["Date"], errors="coerce"
    )

    source = source.dropna(
        subset=["Date", "Country"]
    )

    # -------------------------------------------------------------------------
    # Apply global filters
    # -------------------------------------------------------------------------

    filters = st.session_state.get(
        "mfdl_global_filters", {}
    )

    try:
        data = apply_return_filters(source, filters)
    except Exception as exc:
        st.error(f"Unable to apply global filters: {exc}")
        st.stop()

    return_column = filters.get(
        "return_column", "Log_Return"
    )

    if return_column not in {
        "Log_Return", "Simple_Return"
    }:
        return_column = "Log_Return"

    data[return_column] = pd.to_numeric(
        data[return_column], errors="coerce"
    )

    data[return_column] = data[return_column].replace(
        [np.inf, -np.inf], np.nan
    )

    data = data.dropna(
        subset=[return_column]
    ).sort_values(["Country", "Date"])

    if data.empty:
        st.warning("No valid observations match the selected filters.")
        st.stop()

    available_markets = sorted(
        data["Country"].unique().tolist()
    )

    # -------------------------------------------------------------------------
    # Page-specific controls
    # -------------------------------------------------------------------------

    st.subheader("Distributional Analysis Settings")

    selected_markets = st.multiselect(
        "Markets included in the distributional comparison",
        options=available_markets,
        default=available_markets,
        key="distributional_market_selection"
    )

    if not selected_markets:
        st.info("Select at least one market.")
        st.stop()

    analysis_data = data[
        data["Country"].isin(selected_markets)
    ].copy()

    left, right = st.columns(2)

    with left:
        density_mode = st.selectbox(
            "Distribution display",
            options=[
                "Probability Density",
                "Standardized Probability Density"
            ],
            key="distributional_density_mode"
        )

    with right:
        histogram_bins = st.slider(
            "Histogram bins",
            min_value=20,
            max_value=200,
            value=80,
            step=10,
            key="distributional_histogram_bins"
        )

    st.divider()

    # -------------------------------------------------------------------------
    # Distribution summary
    # -------------------------------------------------------------------------

    summary = calculate_distribution_summary(
        analysis_data, return_column
    )

    if summary.empty:
        st.warning("Unable to calculate distribution statistics.")
        st.stop()

    total_observations = int(
        summary["Observations"].sum()
    )

    st.subheader("Distributional Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Markets Analysed", f"{len(summary):,}")

    with c2:
        st.metric("Total Observations", f"{total_observations:,}")

    with c3:
        st.metric(
            "Average Skewness",
            f"{summary['Skewness'].mean():.4f}"
        )

    with c4:
        st.metric(
            "Average Excess Kurtosis",
            f"{summary['Excess Kurtosis'].mean():.4f}"
        )

    # -------------------------------------------------------------------------
    # Empirical probability density
    # -------------------------------------------------------------------------

    st.subheader("Empirical Probability Density")

    if density_mode == "Standardized Probability Density":

        plot_data = calculate_standardized_returns(
            analysis_data, return_column
        )

        plot_column = "Standardized Return"

        plot_data = plot_data.dropna(
            subset=[plot_column]
        )

        x_label = "Standardized Return"

    else:

        plot_data = analysis_data
        plot_column = return_column
        x_label = "Daily Return"

    if not plot_data.empty:

        fig_density = px.histogram(
            plot_data,
            x=plot_column,
            color="Country",
            histnorm="probability density",
            nbins=histogram_bins,
            opacity=0.45,
            barmode="overlay",
            marginal="rug",
            title=density_mode
        )

        fig_density.update_layout(
            xaxis_title=x_label,
            yaxis_title="Probability Density"
        )

        render_chart(
            fig_density,
            title="Empirical Probability Density",
            height=470,
            key="distributional_empirical_density"
        )

    # -------------------------------------------------------------------------
    # Empirical cumulative distribution functions
    # -------------------------------------------------------------------------

    st.subheader("Empirical Cumulative Distribution Functions")

    cdf_frames = []

    for market, group in analysis_data.groupby("Country"):

        cdf = build_empirical_cdf(
            group[return_column]
        )

        if not cdf.empty:
            cdf["Market"] = market
            cdf_frames.append(cdf)

    if cdf_frames:

        cdf_data = pd.concat(
            cdf_frames, ignore_index=True
        )

        fig_cdf = px.line(
            cdf_data,
            x="Return",
            y="Empirical Probability",
            color="Market",
            title="Empirical Cumulative Distribution Function"
        )

        fig_cdf.update_layout(
            xaxis_title="Daily Return",
            yaxis_title="Empirical Cumulative Probability"
        )

        render_chart(
            fig_cdf,
            title="Empirical CDF Comparison",
            height=470,
            key="distributional_empirical_cdf"
        )

    # -------------------------------------------------------------------------
    # Quantile profiles
    # -------------------------------------------------------------------------

    st.subheader("Empirical Quantile Profiles")

    probabilities = [
        0.01, 0.025, 0.05, 0.10, 0.25,
        0.50, 0.75, 0.90, 0.95, 0.975, 0.99
    ]

    quantiles = calculate_quantile_profiles(
        analysis_data,
        return_column,
        probabilities
    )

    if not quantiles.empty:

        fig_quantiles = px.line(
            quantiles,
            x="Quantile Probability",
            y="Empirical Quantile",
            color="Market",
            markers=True,
            title="Cross-Market Empirical Quantile Profiles"
        )

        fig_quantiles.update_layout(
            xaxis_title="Quantile Probability",
            yaxis_title="Empirical Return Quantile"
        )

        render_chart(
            fig_quantiles,
            title="Empirical Quantile Profiles",
            height=450,
            key="distributional_quantile_profiles"
        )

    # -------------------------------------------------------------------------
    # Skewness and kurtosis
    # -------------------------------------------------------------------------

    st.subheader("Distributional Shape")

    left, right = st.columns(2)

    with left:

        fig_skew = px.bar(
            summary,
            x="Market",
            y="Skewness",
            color="Market",
            title="Empirical Skewness by Market"
        )

        fig_skew.add_hline(y=0, line_dash="dash")

        render_chart(
            fig_skew,
            title="Distributional Skewness",
            height=400,
            key="distributional_skewness"
        )

    with right:

        fig_kurtosis = px.bar(
            summary,
            x="Market",
            y="Excess Kurtosis",
            color="Market",
            title="Empirical Excess Kurtosis by Market"
        )

        fig_kurtosis.add_hline(y=0, line_dash="dash")

        render_chart(
            fig_kurtosis,
            title="Distributional Excess Kurtosis",
            height=400,
            key="distributional_kurtosis"
        )

    # -------------------------------------------------------------------------
    # Tail probability analysis
    # -------------------------------------------------------------------------

    st.subheader("Lower-Tail and Upper-Tail Probabilities")

    thresholds = st.multiselect(
        "Return thresholds",
        options=[
            -0.10, -0.075, -0.05, -0.025,
            0.0, 0.025, 0.05, 0.075, 0.10
        ],
        default=[-0.05, -0.025, 0.025, 0.05],
        format_func=lambda x: f"{x:.1%}",
        key="distributional_tail_thresholds"
    )

    if thresholds:

        tail_data = calculate_tail_probabilities(
            analysis_data,
            return_column,
            thresholds
        )

        tail_data["Threshold Label"] = (
            tail_data["Threshold"].map(
                lambda x: f"{x:.1%}"
            )
        )

        left, right = st.columns(2)

        with left:

            fig_lower = px.bar(
                tail_data,
                x="Threshold Label",
                y="Lower Tail Probability",
                color="Market",
                barmode="group",
                title="Probability of Returns at or Below Threshold"
            )

            fig_lower.update_yaxes(tickformat=".1%")

            render_chart(
                fig_lower,
                title="Lower-Tail Probabilities",
                height=420,
                key="distributional_lower_tail"
            )

        with right:

            fig_upper = px.bar(
                tail_data,
                x="Threshold Label",
                y="Upper Tail Probability",
                color="Market",
                barmode="group",
                title="Probability of Returns at or Above Threshold"
            )

            fig_upper.update_yaxes(tickformat=".1%")

            render_chart(
                fig_upper,
                title="Upper-Tail Probabilities",
                height=420,
                key="distributional_upper_tail"
            )

        with st.expander("View tail probability data"):
            st.dataframe(
                tail_data,
                width="stretch",
                hide_index=True
            )

    else:
        st.info("Select at least one threshold for tail analysis.")

    # -------------------------------------------------------------------------
    # Detailed descriptive statistics
    # -------------------------------------------------------------------------

    st.subheader("Detailed Empirical Distribution Statistics")

    display_summary = summary.copy()

    probability_columns = [
        "Negative Return Probability",
        "Positive Return Probability",
        "Zero Return Probability"
    ]

    for column in probability_columns:
        display_summary[column] = (
            display_summary[column] * 100
        )

    st.dataframe(
        display_summary.round(6),
        width="stretch",
        hide_index=True
    )

    # -------------------------------------------------------------------------
    # Export
    # -------------------------------------------------------------------------

    st.subheader("Export Distributional Results")

    csv_bytes = summary.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Distribution Statistics (CSV)",
        data=csv_bytes,
        file_name="mfdl_distributional_statistics.csv",
        mime="text/csv",
        key="distributional_statistics_download"
    )

    st.caption(
        "Empirical distributions and tail probabilities are calculated "
        "directly from the selected historical return observations. "
        "These are descriptive empirical estimates, not parametric "
        "distribution assumptions or forward-looking forecasts."
    )
