
import io
import numpy as np
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

from dashboard.data import load_core_returns
from dashboard.components.filters import apply_return_filters
from dashboard.components.charts import render_chart


def calculate_market_statistics(frame, return_column):
    """Calculate descriptive and risk statistics for each market."""

    results = []

    for market, group in frame.groupby("Country"):
        values = pd.to_numeric(
            group[return_column], errors="coerce"
        ).replace([np.inf, -np.inf], np.nan).dropna()

        if values.empty:
            continue

        mean_return = values.mean()
        volatility = values.std()
        downside = values[values < 0]

        cumulative = (
            np.exp(values.sum())
            if return_column == "Log_Return"
            else np.prod(1 + values)
        )

        results.append({
            "Market": market,
            "Observations": len(values),
            "Mean Daily Return (%)": mean_return * 100,
            "Median Daily Return (%)": values.median() * 100,
            "Daily Volatility (%)": volatility * 100,
            "Annualised Volatility (%)": volatility * np.sqrt(252) * 100,
            "Minimum Return (%)": values.min() * 100,
            "Maximum Return (%)": values.max() * 100,
            "Positive Return Rate (%)": (values > 0).mean() * 100,
            "Negative Return Rate (%)": (values < 0).mean() * 100,
            "Skewness": values.skew(),
            "Excess Kurtosis": values.kurt(),
            "Cumulative Return (%)": (cumulative - 1) * 100,
            "Historical 5% Quantile (%)": values.quantile(0.05) * 100,
            "Historical 1% Quantile (%)": values.quantile(0.01) * 100,
        })

    return pd.DataFrame(results)


def calculate_drawdown(frame, return_column):
    """Calculate compounded wealth and drawdown for a single market."""

    data = frame.sort_values("Date").copy()

    values = pd.to_numeric(
        data[return_column], errors="coerce"
    ).replace([np.inf, -np.inf], np.nan)

    valid = values.notna()
    data = data.loc[valid].copy()
    values = values.loc[valid]

    if data.empty:
        return pd.DataFrame()

    if return_column == "Log_Return":
        wealth = np.exp(values.cumsum())
    else:
        if (values <= -1).any():
            raise ValueError(
                "Simple returns must be greater than -100% "
                "to calculate compounded wealth."
            )
        wealth = (1 + values).cumprod()

    running_peak = wealth.cummax()
    drawdown = (wealth / running_peak) - 1

    return pd.DataFrame({
        "Date": data["Date"].to_numpy(),
        "Wealth Index": wealth.to_numpy(),
        "Running Peak": running_peak.to_numpy(),
        "Drawdown (%)": drawdown.to_numpy() * 100
    })


def calculate_market_rolling_volatility(
    frame, return_column, window=21
):
    """Calculate annualised rolling volatility."""

    data = frame.sort_values("Date").copy()

    values = pd.to_numeric(
        data[return_column], errors="coerce"
    ).replace([np.inf, -np.inf], np.nan)

    rolling = values.rolling(
        window=window,
        min_periods=window
    ).std() * np.sqrt(252) * 100

    return pd.DataFrame({
        "Date": data["Date"].to_numpy(),
        "Annualised Volatility (%)": rolling.to_numpy()
    })


def _render_metric(label, value):
    st.metric(label, value)


def render_market_explorer():
    st.title("Global Market Explorer")

    st.markdown(
        """
        Explore the return dynamics, distributional characteristics,
        volatility behaviour and downside risk of the selected global
        financial markets.
        """
    )

    # -------------------------------------------------------------------------
    # Load source data and apply global filters
    # -------------------------------------------------------------------------
    try:
        source = load_core_returns()
    except Exception as exc:
        st.error(f"Unable to load market data: {exc}")
        st.stop()

    if source is None or source.empty:
        st.error("The core market dataset is empty.")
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
    source = source.dropna(subset=["Date", "Country"])

    filters = st.session_state.get("mfdl_global_filters", {})

    try:
        filtered = apply_return_filters(source, filters)
    except Exception as exc:
        st.error(f"Unable to apply global filters: {exc}")
        st.stop()

    if filtered.empty:
        st.warning("No observations match the current global filters.")
        st.stop()

    return_column = filters.get("return_column", "Log_Return")

    if return_column not in {"Log_Return", "Simple_Return"}:
        return_column = "Log_Return"

    filtered[return_column] = pd.to_numeric(
        filtered[return_column], errors="coerce"
    )

    filtered[return_column] = filtered[return_column].replace(
        [np.inf, -np.inf], np.nan
    )

    filtered = filtered.dropna(subset=[return_column])
    filtered = filtered.sort_values(["Country", "Date"])

    if filtered.empty:
        st.warning("No valid return observations are available.")
        st.stop()

    # -------------------------------------------------------------------------
    # Market-level controls
    # -------------------------------------------------------------------------
    available_markets = sorted(filtered["Country"].unique().tolist())

    st.subheader("Market Selection")

    selected_markets = st.multiselect(
        "Select markets for detailed analysis",
        options=available_markets,
        default=available_markets[:min(3, len(available_markets))],
        key="market_explorer_selection"
    )

    if not selected_markets:
        st.info("Select at least one market to continue.")
        st.stop()

    market_data = filtered[
        filtered["Country"].isin(selected_markets)
    ].copy()

    # -------------------------------------------------------------------------
    # Analysis settings
    # -------------------------------------------------------------------------
    settings_col1, settings_col2 = st.columns(2)

    with settings_col1:
        rolling_window = st.selectbox(
            "Rolling volatility window",
            options=[21, 42, 63, 126],
            index=0,
            key="market_explorer_rolling_window"
        )

    with settings_col2:
        distribution_bins = st.slider(
            "Histogram bins",
            min_value=20,
            max_value=150,
            value=60,
            step=10,
            key="market_explorer_histogram_bins"
        )

    st.divider()

    # -------------------------------------------------------------------------
    # Statistical indicators
    # -------------------------------------------------------------------------
    st.subheader("Selected Market Indicators")

    stats = calculate_market_statistics(
        market_data, return_column
    )

    if stats.empty:
        st.warning("Unable to calculate market statistics.")
        st.stop()

    total_observations = int(stats["Observations"].sum())
    average_volatility = stats["Annualised Volatility (%)"].mean()
    average_positive_rate = stats["Positive Return Rate (%)"].mean()

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        _render_metric("Markets Selected", f"{len(selected_markets)}")

    with c2:
        _render_metric(
            "Total Observations",
            f"{total_observations:,}"
        )

    with c3:
        _render_metric(
            "Average Annualised Volatility",
            f"{average_volatility:.2f}%"
        )

    with c4:
        _render_metric(
            "Average Positive Return Rate",
            f"{average_positive_rate:.2f}%"
        )

    # -------------------------------------------------------------------------
    # Daily return dynamics
    # -------------------------------------------------------------------------
    st.subheader("Daily Return Dynamics")

    fig_returns = px.line(
        market_data,
        x="Date",
        y=return_column,
        color="Country",
        title="Daily Financial Market Returns",
        labels={
            "Date": "Date",
            "Country": "Market",
            return_column: "Daily Return"
        }
    )

    render_chart(
        fig_returns,
        title="Daily Market Returns",
        height=450,
        key="market_explorer_daily_returns"
    )

    # -------------------------------------------------------------------------
    # Cumulative wealth index
    # -------------------------------------------------------------------------
    st.subheader("Cumulative Wealth Dynamics")

    wealth_frames = []

    for market in selected_markets:
        group = market_data[
            market_data["Country"] == market
        ].sort_values("Date").copy()

        values = group[return_column]

        if return_column == "Log_Return":
            wealth = np.exp(values.cumsum()) * 100
        else:
            if (values <= -1).any():
                continue
            wealth = (1 + values).cumprod() * 100

        wealth_frames.append(pd.DataFrame({
            "Date": group["Date"].to_numpy(),
            "Country": market,
            "Wealth Index": wealth.to_numpy()
        }))

    if wealth_frames:
        wealth_data = pd.concat(
            wealth_frames, ignore_index=True
        )

        fig_wealth = px.line(
            wealth_data,
            x="Date",
            y="Wealth Index",
            color="Country",
            title="Cumulative Wealth Index (Base = 100)",
            labels={
                "Date": "Date",
                "Country": "Market",
                "Wealth Index": "Wealth Index"
            }
        )

        fig_wealth.add_hline(
            y=100,
            line_dash="dash",
            annotation_text="Initial wealth = 100"
        )

        render_chart(
            fig_wealth,
            title="Cumulative Wealth Index",
            height=430,
            key="market_explorer_wealth"
        )
    else:
        st.info("Cumulative wealth could not be calculated.")

    # -------------------------------------------------------------------------
    # Distributional characteristics
    # -------------------------------------------------------------------------
    st.subheader("Return Distribution Analysis")

    col1, col2 = st.columns(2)

    with col1:
        fig_hist = px.histogram(
            market_data,
            x=return_column,
            color="Country",
            marginal="box",
            opacity=0.55,
            barmode="overlay",
            nbins=distribution_bins,
            histnorm="probability density",
            title="Return Distribution Comparison"
        )

        render_chart(
            fig_hist,
            title="Return Distributions",
            height=430,
            key="market_explorer_histogram"
        )

    with col2:
        fig_box = px.box(
            market_data,
            x="Country",
            y=return_column,
            color="Country",
            points="outliers",
            title="Cross-Market Return Dispersion"
        )

        render_chart(
            fig_box,
            title="Return Dispersion",
            height=430,
            key="market_explorer_boxplot"
        )

    # -------------------------------------------------------------------------
    # Rolling volatility
    # -------------------------------------------------------------------------
    st.subheader(
        f"Rolling Volatility — {rolling_window} Trading Days"
    )

    rolling_frames = []

    for market in selected_markets:
        group = market_data[
            market_data["Country"] == market
        ]

        rolling = calculate_market_rolling_volatility(
            group,
            return_column,
            window=rolling_window
        )

        rolling["Country"] = market
        rolling_frames.append(rolling)

    rolling_data = pd.concat(
        rolling_frames, ignore_index=True
    ).dropna(subset=["Annualised Volatility (%)"])

    if not rolling_data.empty:
        fig_rolling = px.line(
            rolling_data,
            x="Date",
            y="Annualised Volatility (%)",
            color="Country",
            title="Rolling Annualised Volatility"
        )

        render_chart(
            fig_rolling,
            title="Rolling Volatility",
            height=430,
            key="market_explorer_rolling_volatility"
        )
    else:
        st.info(
            "Not enough observations for the selected rolling window."
        )

    # -------------------------------------------------------------------------
    # Drawdown analysis
    # -------------------------------------------------------------------------
    st.subheader("Historical Drawdown Analysis")

    drawdown_frames = []

    for market in selected_markets:
        group = market_data[
            market_data["Country"] == market
        ]

        try:
            drawdown = calculate_drawdown(
                group, return_column
            )
        except ValueError as exc:
            st.warning(f"{market}: {exc}")
            continue

        if not drawdown.empty:
            drawdown["Country"] = market
            drawdown_frames.append(drawdown)

    if drawdown_frames:
        drawdown_data = pd.concat(
            drawdown_frames, ignore_index=True
        )

        fig_drawdown = px.line(
            drawdown_data,
            x="Date",
            y="Drawdown (%)",
            color="Country",
            title="Historical Drawdown"
        )

        render_chart(
            fig_drawdown,
            title="Market Drawdown Dynamics",
            height=430,
            key="market_explorer_drawdown"
        )

        max_drawdowns = (
            drawdown_data.groupby("Country")["Drawdown (%)"]
            .min()
            .reset_index()
            .rename(columns={
                "Country": "Market",
                "Drawdown (%)": "Maximum Drawdown (%)"
            })
        )

        st.dataframe(
            max_drawdowns,
            width="stretch",
            hide_index=True
        )

    # -------------------------------------------------------------------------
    # Statistical comparison table
    # -------------------------------------------------------------------------
    st.subheader("Detailed Statistical Comparison")

    st.dataframe(
        stats.round(5),
        width="stretch",
        hide_index=True
    )

    # -------------------------------------------------------------------------
    # Export filtered observations
    # -------------------------------------------------------------------------
    st.subheader("Export Market Data")

    export_data = market_data.sort_values(
        ["Country", "Date"]
    )

    csv_bytes = export_data.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Selected Market Data (CSV)",
        data=csv_bytes,
        file_name="mfdl_finance_selected_market_data.csv",
        mime="text/csv",
        key="market_explorer_csv_download"
    )

    st.caption(
        "Market-level calculations are descriptive statistics based on "
        "the selected processed-return observations. Historical drawdown "
        "is calculated from compounded returns and does not represent "
        "a forecast."
    )
