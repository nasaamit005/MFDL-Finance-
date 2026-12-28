from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard.config import PROJECT_ROOT


ARTIFACTS = {
    "Cross-market risk comparison":
        "outputs/section_06_09/tables/cross_market_risk_comparison.csv",
    "Regime-conditioned risk":
        "outputs/section_06_09/tables/regime_conditioned_risk.csv",
    "Rolling distributional risk":
        "outputs/section_06_09/tables/rolling_distributional_risk.csv",
    "Calibrated barycenter risk":
        "outputs/section_06_09/tables/calibrated_barycenter_risk.csv",
    "Wasserstein stress scenarios":
        "outputs/section_06_09/tables/wasserstein_stress_scenarios.csv",
    "Wasserstein tail decomposition":
        "outputs/section_06_09/tables/wasserstein_tail_decomposition.csv",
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


def load_risk_artifact(relative_path):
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


def prepare_risk_frame(df):
    if df.empty:
        return df.copy()

    result = df.copy()

    rename_map = {
        "market": "Market",
        "country": "Market",
        "ticker": "Market",
        "regime": "Regime",
        "confidence_level": "Confidence",
        "confidence": "Confidence",
    }

    for col in list(result.columns):
        key = str(col).strip().lower()
        if key in rename_map and col != rename_map[key]:
            result = result.rename(columns={col: rename_map[key]})

    date_col = find_column(
        result,
        ["window_end", "Date", "forecast_origin", "target_date"]
    )

    if date_col and date_col != "Date":
        result = result.rename(columns={date_col: "Date"})

    if "Date" in result.columns:
        result["Date"] = pd.to_datetime(result["Date"], errors="coerce")

    return result


def calculate_risk_summary(df):
    """Summarise available numeric risk measures by market and regime."""
    if df.empty:
        return pd.DataFrame()

    group_cols = [
        c for c in ["Market", "Regime", "Confidence"]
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


def calculate_var_es_gap(df, var_col, es_col):
    """Calculate the ES minus VaR difference without changing source data."""
    if var_col not in df.columns or es_col not in df.columns:
        return pd.DataFrame()

    result = df.copy()
    result["VaR_ES_Gap"] = (
        pd.to_numeric(result[es_col], errors="coerce")
        - pd.to_numeric(result[var_col], errors="coerce")
    )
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
        key=f"risk_download_{filename}"
    )

    if len(df) > max_rows:
        st.caption(f"Displaying {max_rows:,} of {len(df):,} rows.")


def _apply_filters(df, markets, regimes, confidences):
    if df.empty:
        return df.copy()

    result = df.copy()

    if "Market" in result.columns and markets:
        result = result[
            result["Market"].astype(str).isin(markets)
        ]

    if "Regime" in result.columns and regimes:
        result = result[
            result["Regime"].astype(str).isin(regimes)
        ]

    if "Confidence" in result.columns and confidences:
        result = result[
            result["Confidence"].astype(str).isin(confidences)
        ]

    return result.copy()


def render_quantitative_risk():
    st.title("Quantitative Risk")
    st.caption(
        "Value-at-Risk, Expected Shortfall, regime-conditioned risk, "
        "rolling distributional risk and Wasserstein stress diagnostics."
    )

    st.info(
        "This page presents existing project risk outputs. "
        "It does not recalculate risk forecasts, refit models or modify data."
    )

    # Avoid automatically loading large forecast-level files.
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

        # Skip unusually large files until explicitly selected by user.
        if exists and size_mb <= 30:
            loaded[label] = prepare_risk_frame(
                load_risk_artifact(relative_path)
            )
        else:
            loaded[label] = pd.DataFrame()

    with st.expander("Risk artifact inventory", expanded=False):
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
            "No eligible risk artifacts were found. "
            "Check the output paths and file sizes."
        )
        return

    cross_market = loaded["Cross-market risk comparison"]
    regime_risk = loaded["Regime-conditioned risk"]
    rolling_risk = loaded["Rolling distributional risk"]
    barycenter_risk = loaded["Calibrated barycenter risk"]
    stress = loaded["Wasserstein stress scenarios"]
    tail = loaded["Wasserstein tail decomposition"]

    # Sidebar filters
    st.sidebar.markdown("---")
    st.sidebar.subheader("Risk filters")

    market_values = set()
    regime_values = set()
    confidence_values = set()

    for df in available.values():
        if "Market" in df.columns:
            market_values.update(df["Market"].dropna().astype(str))
        if "Regime" in df.columns:
            regime_values.update(df["Regime"].dropna().astype(str))
        if "Confidence" in df.columns:
            confidence_values.update(df["Confidence"].dropna().astype(str))

    market_options = sorted(market_values)
    regime_options = sorted(regime_values)
    confidence_options = sorted(confidence_values)

    markets = (
        st.sidebar.multiselect(
            "Markets", market_options,
            default=market_options,
            key="risk_markets"
        )
        if market_options else []
    )

    regimes = (
        st.sidebar.multiselect(
            "Regimes", regime_options,
            default=regime_options,
            key="risk_regimes"
        )
        if regime_options else []
    )

    confidences = (
        st.sidebar.multiselect(
            "Confidence levels", confidence_options,
            default=confidence_options,
            key="risk_confidences"
        )
        if confidence_options else []
    )

    cross_market = _apply_filters(
        cross_market, markets, regimes, confidences
    )
    regime_risk = _apply_filters(
        regime_risk, markets, regimes, confidences
    )
    rolling_risk = _apply_filters(
        rolling_risk, markets, regimes, confidences
    )
    barycenter_risk = _apply_filters(
        barycenter_risk, markets, regimes, confidences
    )
    stress = _apply_filters(stress, markets, regimes, confidences)
    tail = _apply_filters(tail, markets, regimes, confidences)

    # Overview metrics
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Markets selected", f"{len(markets):,}")
    with c2:
        st.metric("Regimes selected", f"{len(regimes):,}")
    with c3:
        st.metric("Confidence levels", f"{len(confidences):,}")
    with c4:
        st.metric("Stress records", f"{len(stress):,}")

    st.divider()

    tabs = st.tabs([
        "Risk Overview",
        "VaR & Expected Shortfall",
        "Regime-Conditioned Risk",
        "Rolling Risk",
        "Wasserstein Stress",
        "Tail Decomposition",
        "Data Explorer"
    ])

    # 1. Risk overview
    with tabs[0]:
        st.subheader("Cross-Market Risk Comparison")

        if cross_market.empty:
            st.warning("Cross-market risk comparison is unavailable.")
        else:
            summary = calculate_risk_summary(cross_market)
            _display_table(
                summary if not summary.empty else cross_market,
                "mfdl_cross_market_risk_summary.csv"
            )

            numeric = [
                c for c in cross_market.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Risk measure",
                    numeric,
                    key="risk_overview_metric"
                )

                category = (
                    "Market" if "Market" in cross_market.columns
                    else cross_market.index
                )

                fig = px.bar(
                    cross_market,
                    x=category,
                    y=metric,
                    color="Confidence" if "Confidence" in cross_market.columns else None,
                    barmode="group",
                    title=f"Cross-market comparison: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")

    # 2. VaR and ES
    with tabs[1]:
        st.subheader("Value-at-Risk and Expected Shortfall")

        risk_source = (
            cross_market if not cross_market.empty
            else barycenter_risk
        )

        if risk_source.empty:
            st.warning("No VaR/ES comparison data is available.")
        else:
            var_col = find_column(
                risk_source, ["var", "value_at_risk"]
            )
            es_col = find_column(
                risk_source,
                ["expected_shortfall", "expected shortfall", "es"]
            )

            if var_col and es_col:
                gap_df = calculate_var_es_gap(
                    risk_source, var_col, es_col
                )

                st.markdown("#### VaR–ES comparison")
                _display_table(
                    gap_df, "mfdl_var_expected_shortfall.csv"
                )

                chart_df = gap_df.copy()
                for col in [var_col, es_col]:
                    chart_df[col] = pd.to_numeric(
                        chart_df[col], errors="coerce"
                    )

                if "Market" in chart_df.columns:
                    fig = go.Figure()

                    fig.add_trace(go.Bar(
                        x=chart_df["Market"],
                        y=chart_df[var_col],
                        name="VaR"
                    ))

                    fig.add_trace(go.Bar(
                        x=chart_df["Market"],
                        y=chart_df[es_col],
                        name="Expected Shortfall"
                    ))

                    fig.update_layout(
                        barmode="group",
                        title="VaR and Expected Shortfall by market",
                        template="plotly_white",
                        height=460
                    )
                    st.plotly_chart(fig, width="stretch")
            else:
                st.info(
                    "The selected risk artifact does not contain "
                    "recognised VaR and Expected Shortfall columns."
                )
                _display_table(
                    risk_source, "mfdl_risk_source_data.csv"
                )

        if not barycenter_risk.empty:
            st.markdown("#### Calibrated Barycenter Risk")
            _display_table(
                barycenter_risk,
                "mfdl_calibrated_barycenter_risk.csv"
            )

    # 3. Regime-conditioned risk
    with tabs[2]:
        st.subheader("Regime-Conditioned Risk")

        if regime_risk.empty:
            st.warning("Regime-conditioned risk artifact unavailable.")
        else:
            _display_table(
                regime_risk, "mfdl_regime_conditioned_risk.csv"
            )

            numeric = [
                c for c in regime_risk.select_dtypes(include=np.number)
                .columns
            ]

            if numeric:
                metric = st.selectbox(
                    "Regime risk metric",
                    numeric,
                    key="regime_risk_metric"
                )

                fig = px.bar(
                    regime_risk,
                    x="Regime" if "Regime" in regime_risk.columns else regime_risk.index,
                    y=metric,
                    color="Market" if "Market" in regime_risk.columns else None,
                    barmode="group",
                    title=f"{metric} by regime",
                    template="plotly_white"
                )
                fig.update_layout(height=470)
                st.plotly_chart(fig, width="stretch")

    # 4. Rolling risk
    with tabs[3]:
        st.subheader("Rolling Distributional Risk")

        if rolling_risk.empty:
            st.warning("Rolling distributional risk artifact unavailable.")
        else:
            _display_table(
                rolling_risk, "mfdl_rolling_distributional_risk.csv"
            )

            date_col = find_column(
                rolling_risk, ["Date", "window_end"]
            )
            numeric = [
                c for c in rolling_risk.select_dtypes(include=np.number)
                .columns
            ]

            if date_col and numeric:
                metric = st.selectbox(
                    "Rolling risk measure",
                    numeric,
                    key="rolling_risk_metric"
                )

                chart_df = rolling_risk.dropna(subset=[date_col]).sort_values(
                    date_col
                )

                fig = px.line(
                    chart_df,
                    x=date_col,
                    y=metric,
                    color="Market" if "Market" in chart_df.columns else None,
                    title=f"Rolling distributional risk: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=490)
                st.plotly_chart(fig, width="stretch")

    # 5. Wasserstein stress analysis
    with tabs[4]:
        st.subheader("Wasserstein Stress Scenarios")

        if stress.empty:
            st.warning("Wasserstein stress scenario artifact unavailable.")
        else:
            _display_table(
                stress, "mfdl_wasserstein_stress_scenarios.csv"
            )

            metric = find_column(
                stress, ["delta_var", "delta_es", "stress_intensity"]
            )

            if metric:
                fig = px.box(
                    stress,
                    x="Market" if "Market" in stress.columns else None,
                    y=metric,
                    color="stress_regime" if "stress_regime" in stress.columns else None,
                    title=f"Stress distribution: {metric}",
                    template="plotly_white"
                )
                fig.update_layout(height=480)
                st.plotly_chart(fig, width="stretch")

    # 6. Tail decomposition
    with tabs[5]:
        st.subheader("Wasserstein Tail Decomposition")

        if tail.empty:
            st.warning("Wasserstein tail decomposition is unavailable.")
        else:
            _display_table(
                tail, "mfdl_wasserstein_tail_decomposition.csv"
            )

            share_cols = [
                c for c in [
                    "lower_tail_share",
                    "central_share",
                    "upper_tail_share"
                ]
                if c in tail.columns
            ]

            if share_cols:
                if "Market" in tail.columns:
                    chart_df = (
                        tail.groupby("Market")[share_cols]
                        .mean()
                        .reset_index()
                    )
                    fig = px.bar(
                        chart_df,
                        x="Market",
                        y=share_cols,
                        barmode="stack",
                        title="Average Wasserstein cost shares",
                        template="plotly_white"
                    )
                    fig.update_layout(
                        height=470,
                        yaxis_title="Share"
                    )
                    st.plotly_chart(fig, width="stretch")

    # 7. Data explorer
    with tabs[6]:
        st.subheader("Risk Artifact Explorer")

        names = [name for name, df in loaded.items() if not df.empty]

        if names:
            selected_name = st.selectbox(
                "Select risk artifact",
                names,
                key="risk_artifact_selector"
            )

            selected_df = _apply_filters(
                loaded[selected_name],
                markets, regimes, confidences
            )

            st.caption(
                f"Rows: {len(selected_df):,} | "
                f"Columns: {len(selected_df.columns):,}"
            )

            _display_table(
                selected_df, "mfdl_quantitative_risk_artifact.csv"
            )

    st.divider()
    st.caption(
        "MFDL-Finance | Quantitative Risk | Read-only analytical dashboard"
    )


def render_page():
    """Compatibility alias for dashboard navigation."""
    render_quantitative_risk()
