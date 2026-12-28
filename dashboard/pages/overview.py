
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from dashboard.data import load_core_returns
from dashboard.components.filters import apply_return_filters
from dashboard.components.charts import render_chart


def _format_number(value, decimals=2):
    if value is None or not np.isfinite(value):
        return "N/A"
    return f"{value:,.{decimals}f}"


def _calculate_cumulative_performance(frame, return_column):
    """
    Calculate cumulative performance independently for each market.
    Log returns use exp(cumulative sum); simple returns use compounding.
    """
    records = []

    for market, group in frame.groupby("Country"):
        group = group.sort_values("Date").copy()
        returns = pd.to_numeric(group[return_column], errors="coerce")
        returns = returns.replace([np.inf, -np.inf], np.nan).dropna()

        if returns.empty:
            continue

        if return_column == "Log_Return":
            cumulative = np.exp(returns.cumsum()) * 100
        else:
            valid = returns > -1
            returns = returns[valid]
            if returns.empty:
                continue
            cumulative = (1 + returns).cumprod() * 100

        dates = group.loc[returns.index, "Date"]

        records.append(pd.DataFrame({
            "Date": dates.to_numpy(),
            "Country": market,
            "Cumulative Performance Index": cumulative.to_numpy()
        }))

    if not records:
        return pd.DataFrame(
            columns=["Date", "Country", "Cumulative Performance Index"]
        )

    return pd.concat(records, ignore_index=True)


def _calculate_rolling_volatility(frame, return_column, window=21):
    records = []

    for market, group in frame.groupby("Country"):
        group = group.sort_values("Date").copy()
        returns = pd.to_numeric(group[return_column], errors="coerce")
        returns = returns.replace([np.inf, -np.inf], np.nan)

        rolling = returns.rolling(window=window, min_periods=window).std()
        annualised = rolling * np.sqrt(252) * 100

        temp = pd.DataFrame({
            "Date": group["Date"].to_numpy(),
            "Country": market,
            "Annualised Rolling Volatility (%)": annualised.to_numpy()
        })

        records.append(temp.dropna())

    if not records:
        return pd.DataFrame(
            columns=["Date", "Country", "Annualised Rolling Volatility (%)"]
        )

    return pd.concat(records, ignore_index=True)


def _metric_card(label, value, help_text=None):
    st.metric(label=label, value=value, help=help_text)


def render_overview():
    st.title("MFDL-Finance | Executive Overview")

    st.markdown(
        """
        **Mathematical Foundations of Distributional Learning for Financial Markets**

        An integrated analytical dashboard for global financial-market
        distributions, Wasserstein geometry, regime detection, volatility
        modelling and quantitative risk.
        """
    )

    # -------------------------------------------------------------------------
    # Load and filter core financial data
    # -------------------------------------------------------------------------
    try:
        source = load_core_returns()
    except Exception as exc:
        st.error(f"Unable to load the core financial returns dataset: {exc}")
        st.stop()

    if source is None or source.empty:
        st.error("The core financial returns dataset is empty.")
        st.stop()

    required = {"Date", "Country", "Simple_Return", "Log_Return"}
    missing = required.difference(source.columns)

    if missing:
        st.error(f"Required dataset columns are missing: {sorted(missing)}")
        st.stop()

    source = source.copy()
    source["Date"] = pd.to_datetime(source["Date"], errors="coerce")
    source = source.dropna(subset=["Date", "Country"])

    filters = st.session_state.get("mfdl_global_filters", {})

    try:
        filtered = apply_return_filters(source, filters)
    except Exception as exc:
        st.error(f"Unable to apply dashboard filters: {exc}")
        st.stop()

    return_column = filters.get("return_column", "Log_Return")
    return_label = filters.get("return_label", "Logarithmic Returns")

    if return_column not in {"Log_Return", "Simple_Return"}:
        return_column = "Log_Return"

    if filtered.empty:
        st.warning(
            "No observations match the selected filters. "
            "Please select at least one market and a valid date range."
        )
        st.stop()

    filtered = filtered.copy()
    filtered[return_column] = pd.to_numeric(
        filtered[return_column], errors="coerce"
    )
    filtered[return_column] = filtered[return_column].replace(
        [np.inf, -np.inf], np.nan
    )
    filtered = filtered.dropna(subset=[return_column])

    if filtered.empty:
        st.warning("No valid return observations are available.")
        st.stop()

    filtered = filtered.sort_values(["Country", "Date"])

    markets = sorted(filtered["Country"].unique().tolist())
    observations = len(filtered)
    first_date = filtered["Date"].min()
    last_date = filtered["Date"].max()
    trading_days = filtered.groupby("Country").size()

    returns = filtered[return_column]
    mean_return = returns.mean() * 100
    volatility = returns.std() * np.sqrt(252) * 100
    positive_rate = (returns > 0).mean() * 100

    # -------------------------------------------------------------------------
    # Executive KPI section
    # -------------------------------------------------------------------------
    st.subheader("Executive Indicators")

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        _metric_card("Markets Selected", f"{len(markets):,}")

    with k2:
        _metric_card("Return Observations", f"{observations:,}")

    with k3:
        _metric_card(
            "Mean Daily Return",
            f"{mean_return:.4f}%",
            "Arithmetic mean of the selected daily return observations."
        )

    with k4:
        _metric_card(
            "Annualised Volatility",
            f"{volatility:.2f}%",
            "Standard deviation of daily returns multiplied by sqrt(252)."
        )

    k5, k6, k7, k8 = st.columns(4)

    with k5:
        _metric_card("Positive Return Days", f"{positive_rate:.2f}%")

    with k6:
        _metric_card(
            "First Observation",
            first_date.strftime("%d %b %Y")
        )

    with k7:
        _metric_card(
            "Last Observation",
            last_date.strftime("%d %b %Y")
        )

    with k8:
        _metric_card(
            "Return Measure",
            "Logarithmic" if return_column == "Log_Return" else "Simple"
        )

    st.caption(
        f"Current analytical selection: {', '.join(markets)} | "
        f"{return_label} | {observations:,} valid observations"
    )

    st.divider()

    # -------------------------------------------------------------------------
    # Cumulative market performance
    # -------------------------------------------------------------------------
    st.subheader("Global Market Performance")

    performance = _calculate_cumulative_performance(
        filtered, return_column
    )

    if not performance.empty:
        fig_performance = px.line(
            performance,
            x="Date",
            y="Cumulative Performance Index",
            color="Country",
            title="Cumulative Performance Index",
            labels={
                "Date": "Date",
                "Country": "Market",
                "Cumulative Performance Index": "Index (Base = 100)"
            },
            hover_data={
                "Cumulative Performance Index": ":.3f"
            }
        )

        fig_performance.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="Base = 100",
            annotation_position="bottom right"
        )

        render_chart(
            fig_performance,
            title="Cumulative Market Performance",
            height=480,
            key="overview_cumulative_performance"
        )
    else:
        st.info("Cumulative performance cannot be calculated for this selection.")

    # -------------------------------------------------------------------------
    # Distributional comparison
    # -------------------------------------------------------------------------
    st.subheader("Cross-Market Return Distributions")

    left, right = st.columns(2)

    with left:
        fig_box = px.box(
            filtered,
            x="Country",
            y=return_column,
            color="Country",
            points="outliers",
            title="Daily Return Distribution by Market",
            labels={
                "Country": "Market",
                return_column: return_label
            }
        )

        render_chart(
            fig_box,
            title="Return Distribution Comparison",
            height=430,
            key="overview_return_boxplot"
        )

    with right:
        fig_hist = px.histogram(
            filtered,
            x=return_column,
            color="Country",
            marginal="box",
            opacity=0.55,
            barmode="overlay",
            nbins=80,
            histnorm="probability density",
            title="Return Density Comparison",
            labels={return_column: return_label}
        )

        render_chart(
            fig_hist,
            title="Cross-Market Return Density",
            height=430,
            key="overview_return_density"
        )

    # -------------------------------------------------------------------------
    # Rolling annualised volatility
    # -------------------------------------------------------------------------
    st.subheader("Rolling Volatility Dynamics")

    rolling = _calculate_rolling_volatility(
        filtered,
        return_column,
        window=21
    )

    if not rolling.empty:
        fig_vol = px.line(
            rolling,
            x="Date",
            y="Annualised Rolling Volatility (%)",
            color="Country",
            title="21-Trading-Day Rolling Annualised Volatility",
            labels={
                "Date": "Date",
                "Country": "Market",
                "Annualised Rolling Volatility (%)": "Volatility (%)"
            }
        )

        render_chart(
            fig_vol,
            title="Rolling Annualised Volatility",
            height=440,
            key="overview_rolling_volatility"
        )
    else:
        st.info(
            "Insufficient observations for the 21-day rolling volatility chart."
        )

    # -------------------------------------------------------------------------
    # Market-level descriptive statistics
    # -------------------------------------------------------------------------
    st.subheader("Market-Level Statistical Summary")

    summary = (
        filtered.groupby("Country")[return_column]
        .agg(
            Observations="count",
            Mean_Return="mean",
            Median_Return="median",
            Standard_Deviation="std",
            Minimum="min",
            Maximum="max"
        )
        .reset_index()
        .rename(columns={"Country": "Market"})
    )

    summary["Annualised_Volatility"] = (
        summary["Standard_Deviation"] * np.sqrt(252)
    )

    summary["Positive_Return_Rate"] = (
        filtered.assign(
            Positive=filtered[return_column] > 0
        )
        .groupby("Country")["Positive"]
        .mean()
        .reindex(summary["Market"])
        .to_numpy()
    )

    percentage_columns = [
        "Mean_Return",
        "Median_Return",
        "Standard_Deviation",
        "Minimum",
        "Maximum",
        "Annualised_Volatility",
        "Positive_Return_Rate"
    ]

    for column in percentage_columns:
        summary[column] = summary[column] * 100

    display_summary = summary.copy()

    for column in percentage_columns:
        display_summary[column] = display_summary[column].map(
            lambda x: f"{x:.4f}%" if pd.notna(x) else "N/A"
        )

    st.dataframe(
        display_summary,
        width="stretch",
        hide_index=True
    )

    # -------------------------------------------------------------------------
    # Data quality and coverage
    # -------------------------------------------------------------------------
    st.subheader("Data Coverage and Quality")

    total_missing = int(filtered.isna().sum().sum())
    duplicate_market_dates = int(
        filtered.duplicated(subset=["Country", "Date"]).sum()
    )
    nonfinite_returns = int(
        (~np.isfinite(filtered[return_column])).sum()
    )

    q1, q2, q3, q4 = st.columns(4)

    with q1:
        _metric_card("Missing Values", f"{total_missing:,}")

    with q2:
        _metric_card("Duplicate Market-Dates", f"{duplicate_market_dates:,}")

    with q3:
        _metric_card("Non-Finite Returns", f"{nonfinite_returns:,}")

    with q4:
        _metric_card(
            "Markets with Data",
            f"{len(markets):,} / {source['Country'].nunique():,}"
        )

    coverage = (
        filtered.groupby("Country")
        .agg(
            Observations=("Date", "count"),
            Start_Date=("Date", "min"),
            End_Date=("Date", "max")
        )
        .reset_index()
        .rename(columns={"Country": "Market"})
    )

    st.dataframe(
        coverage,
        width="stretch",
        hide_index=True
    )

    st.caption(
        "All figures are calculated from the selected processed-return "
        "observations. The dashboard does not modify the underlying "
        "analytical data or retrain project models."
    )
