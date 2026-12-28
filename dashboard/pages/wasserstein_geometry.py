from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard.config import PROJECT_ROOT
from dashboard.components.charts import apply_chart_theme


# =============================================================================
# DATA ACCESS
# =============================================================================

def _project_path(relative_path):
    """Resolve an artifact path within the configured project directory."""
    root = Path(PROJECT_ROOT).resolve()
    path = (root / relative_path).resolve()

    if path != root and root not in path.parents:
        raise ValueError("Artifact path is outside the project directory.")

    return path


@st.cache_data(show_spinner=False)
def _read_csv(relative_path):
    """Read a project CSV artifact using Streamlit's data cache."""
    path = _project_path(relative_path)

    if not path.exists():
        return None

    return pd.read_csv(path)


def _load_optional(relative_path):
    try:
        return _read_csv(relative_path)
    except Exception as exc:
        st.warning(
            f"Could not load `{relative_path}`: {exc}"
        )
        return None


def _matrix_from_csv(relative_path):
    """Convert an index-column CSV into a labelled square distance matrix."""
    df = _load_optional(relative_path)

    if df is None or df.empty:
        return None

    index_col = (
        "Unnamed: 0"
        if "Unnamed: 0" in df.columns
        else df.columns[0]
    )

    matrix = df.set_index(index_col)
    matrix.index = matrix.index.astype(str)
    matrix.columns = matrix.columns.astype(str)

    matrix = matrix.apply(pd.to_numeric, errors="coerce")

    common = [
        label for label in matrix.index
        if label in matrix.columns
    ]

    if not common:
        return None

    matrix = matrix.loc[common, common]

    if matrix.empty or matrix.isna().all().all():
        return None

    return matrix


def _metric_card(label, value, help_text=None):
    st.metric(label=label, value=value, help=help_text)


# =============================================================================
# ANALYTICAL TRANSFORMATIONS
# =============================================================================

def calculate_matrix_summary(matrix):
    """Summarise off-diagonal distances without counting both directions."""
    if matrix is None or matrix.shape[0] < 2:
        return {}

    values = matrix.to_numpy(dtype=float)
    upper = values[np.triu_indices_from(values, k=1)]
    upper = upper[np.isfinite(upper)]

    if len(upper) == 0:
        return {}

    return {
        "pairs": int(len(upper)),
        "mean": float(np.mean(upper)),
        "median": float(np.median(upper)),
        "minimum": float(np.min(upper)),
        "maximum": float(np.max(upper)),
    }


def prepare_barycenter_quantiles(df):
    """Prepare cluster barycenter quantiles for plotting."""
    if df is None or df.empty:
        return None

    required = {
        "probability_lower",
        "probability_upper",
    }

    if not required.issubset(df.columns):
        return None

    result = df.copy()

    result["probability_midpoint"] = (
        pd.to_numeric(result["probability_lower"], errors="coerce")
        + pd.to_numeric(result["probability_upper"], errors="coerce")
    ) / 2

    for col in ["cluster_1", "cluster_2"]:
        if col in result.columns:
            result[col] = pd.to_numeric(result[col], errors="coerce")

    result = result.dropna(subset=["probability_midpoint"])
    return result.sort_values("probability_midpoint")


def prepare_drift_data(df, selected_markets):
    if df is None or df.empty:
        return None

    required = {
        "market",
        "current_window_end",
        "wasserstein_1_drift",
    }

    if not required.issubset(df.columns):
        return None

    result = df.copy()
    result["current_window_end"] = pd.to_datetime(
        result["current_window_end"], errors="coerce"
    )
    result["wasserstein_1_drift"] = pd.to_numeric(
        result["wasserstein_1_drift"], errors="coerce"
    )

    result = result.dropna(
        subset=["current_window_end", "wasserstein_1_drift"]
    )

    if selected_markets:
        result = result[result["market"].isin(selected_markets)]

    return result.sort_values("current_window_end")


def prepare_tail_decomposition(df, selected_markets):
    if df is None or df.empty:
        return None

    required = {
        "market",
        "window_end",
        "lower_tail_share",
        "central_share",
        "upper_tail_share",
    }

    if not required.issubset(df.columns):
        return None

    result = df.copy()
    result["window_end"] = pd.to_datetime(
        result["window_end"], errors="coerce"
    )

    for col in [
        "lower_tail_share",
        "central_share",
        "upper_tail_share",
    ]:
        result[col] = pd.to_numeric(result[col], errors="coerce")

    result = result.dropna(subset=["window_end"])

    if selected_markets:
        result = result[result["market"].isin(selected_markets)]

    return result.sort_values("window_end")


# =============================================================================
# CHART HELPERS
# =============================================================================

def _style(fig, height=480):
    try:
        fig = apply_chart_theme(fig)
    except Exception:
        fig.update_layout(
            template="plotly_white",
            font=dict(family="Arial", size=12),
            margin=dict(l=35, r=25, t=55, b=35),
        )

    fig.update_layout(
        height=height,
        hovermode="closest",
        margin=dict(l=35, r=25, t=55, b=35),
    )
    return fig


def _render_heatmap(matrix, title, colorbar_title):
    if matrix is None:
        st.info("This distance matrix is not available.")
        return

    fig = go.Figure(
        data=go.Heatmap(
            z=matrix.to_numpy(dtype=float),
            x=matrix.columns.tolist(),
            y=matrix.index.tolist(),
            colorscale="Viridis",
            colorbar=dict(title=colorbar_title),
            hovertemplate=(
                "Market A: %{y}<br>"
                "Market B: %{x}<br>"
                "Distance: %{z:.6f}<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        title=title,
        xaxis_title="Market",
        yaxis_title="Market",
    )

    st.plotly_chart(_style(fig, 520), width="stretch")


# =============================================================================
# MAIN PAGE
# =============================================================================

def render_wasserstein_geometry():

    st.title("Wasserstein Geometry")
    st.caption(
        "Optimal-transport geometry, distributional barycenters, "
        "cross-market distances and regime-conditioned risk."
    )

    st.markdown(
        """
        This module explores the geometry of financial return
        distributions using Wasserstein distances and distributional
        barycenters. The visualisations use the project's saved analytical
        outputs; they do not refit clustering or recompute model estimates.
        """
    )

    # -------------------------------------------------------------------------
    # Load verified core artifacts
    # -------------------------------------------------------------------------

    w1_matrix = _matrix_from_csv(
        "outputs/tables/mfdl05_section52_wasserstein_1.csv"
    )

    w2_matrix = _matrix_from_csv(
        "outputs/tables/mfdl05_section52_wasserstein_2.csv"
    )

    energy_matrix = _matrix_from_csv(
        "outputs/tables/mfdl04_section46_raw_energy_distance_matrix.csv"
    )

    cluster_matrix = _matrix_from_csv(
        "outputs/tables/mfdl05_section56_distance_matrix.csv"
    )

    market_distances = _load_optional(
        "outputs/tables/mfdl05_section56_market_distances.csv"
    )

    barycenter_quantiles = _load_optional(
        "outputs/tables/mfdl05_section56_barycenters.csv"
    )

    regime_characteristics = _load_optional(
        "outputs/section_06_05/tables/regime_barycenter_characteristics.csv"
    )

    calibrated_risk = _load_optional(
        "outputs/section_06_09/tables/calibrated_barycenter_risk.csv"
    )

    drift_data = _load_optional(
        "outputs/tables/mfdl04_section47_wasserstein_distributional_drift.csv"
    )

    tail_decomposition = _load_optional(
        "outputs/section_06_09/tables/wasserstein_tail_decomposition.csv"
    )

    # -------------------------------------------------------------------------
    # Global page controls
    # -------------------------------------------------------------------------

    available_markets = []

    if market_distances is not None and "market" in market_distances.columns:
        available_markets = sorted(
            market_distances["market"].dropna().astype(str).unique().tolist()
        )

    if not available_markets and w1_matrix is not None:
        available_markets = w1_matrix.index.tolist()

    st.sidebar.markdown("---")
    st.sidebar.subheader("Wasserstein Geometry Controls")

    selected_markets = st.sidebar.multiselect(
        "Markets",
        options=available_markets,
        default=available_markets,
        key="wasserstein_geometry_markets",
    )

    selected_metric = st.sidebar.selectbox(
        "Distance measure",
        options=["Wasserstein-1", "Wasserstein-2", "Energy distance"],
        key="wasserstein_geometry_metric",
    )

    # -------------------------------------------------------------------------
    # KPI summary
    # -------------------------------------------------------------------------

    matrix_lookup = {
        "Wasserstein-1": w1_matrix,
        "Wasserstein-2": w2_matrix,
        "Energy distance": energy_matrix,
    }

    selected_matrix = matrix_lookup[selected_metric]
    summary = calculate_matrix_summary(selected_matrix)

    cluster_count = (
        int(market_distances["cluster"].nunique())
        if market_distances is not None
        and "cluster" in market_distances.columns
        else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        _metric_card(
            "Markets represented",
            f"{len(available_markets)}",
        )

    with c2:
        _metric_card(
            "Unique market pairs",
            f"{summary.get('pairs', 0):,}",
        )

    with c3:
        _metric_card(
            "Mean pairwise distance",
            f"{summary.get('mean', np.nan):.6f}"
            if summary else "N/A",
        )

    with c4:
        _metric_card(
            "Identified clusters",
            f"{cluster_count}" if cluster_count else "N/A",
        )

    st.divider()

    # -------------------------------------------------------------------------
    # Section 1: Cross-market geometry
    # -------------------------------------------------------------------------

    st.header("1. Cross-Market Distributional Geometry")

    st.markdown(
        """
        Pairwise distance matrices quantify differences between empirical
        market return distributions. The diagonal represents each market's
        distance from itself.
        """
    )

    matrix_tabs = st.tabs([
        "Selected distance",
        "Wasserstein-1",
        "Wasserstein-2",
        "Energy distance",
    ])

    with matrix_tabs[0]:
        if selected_matrix is not None:
            available = [
                m for m in selected_markets
                if m in selected_matrix.index
            ]
            view = selected_matrix.loc[available, available]
            _render_heatmap(
                view,
                f"{selected_metric} — Selected Markets",
                "Distance",
            )
        else:
            st.info("Selected distance matrix is unavailable.")

    with matrix_tabs[1]:
        if w1_matrix is not None:
            available = [
                m for m in selected_markets if m in w1_matrix.index
            ]
            _render_heatmap(
                w1_matrix.loc[available, available],
                "Pairwise Wasserstein-1 Distance",
                "W1",
            )
        else:
            st.info("Wasserstein-1 matrix unavailable.")

    with matrix_tabs[2]:
        if w2_matrix is not None:
            available = [
                m for m in selected_markets if m in w2_matrix.index
            ]
            _render_heatmap(
                w2_matrix.loc[available, available],
                "Pairwise Wasserstein-2 Distance",
                "W2",
            )
        else:
            st.info("Wasserstein-2 matrix unavailable.")

    with matrix_tabs[3]:
        if energy_matrix is not None:
            available = [
                m for m in selected_markets if m in energy_matrix.index
            ]
            _render_heatmap(
                energy_matrix.loc[available, available],
                "Pairwise Energy Distance",
                "Energy",
            )
        else:
            st.info("Energy distance matrix unavailable.")

    # -------------------------------------------------------------------------
    # Section 2: Wasserstein clustering
    # -------------------------------------------------------------------------

    st.divider()
    st.header("2. Wasserstein Clustering and Barycenter Distances")

    if market_distances is not None and not market_distances.empty:

        required = {
            "market",
            "cluster",
            "W2_to_cluster_barycenter",
        }

        if required.issubset(market_distances.columns):

            md = market_distances.copy()
            md["market"] = md["market"].astype(str)
            md["cluster"] = md["cluster"].astype(str)
            md["W2_to_cluster_barycenter"] = pd.to_numeric(
                md["W2_to_cluster_barycenter"], errors="coerce"
            )

            md = md[md["market"].isin(selected_markets)]

            cluster_options = sorted(md["cluster"].dropna().unique())

            if cluster_options:
                chosen_clusters = st.multiselect(
                    "Clusters to display",
                    options=cluster_options,
                    default=cluster_options,
                    key="wasserstein_geometry_clusters",
                )

                md = md[md["cluster"].isin(chosen_clusters)]

            fig = px.bar(
                md.sort_values("W2_to_cluster_barycenter"),
                x="market",
                y="W2_to_cluster_barycenter",
                color="cluster",
                barmode="group",
                title="Market Distance to Assigned Cluster Barycenter",
                labels={
                    "market": "Market",
                    "W2_to_cluster_barycenter": "W2 distance",
                    "cluster": "Cluster",
                },
                hover_data={
                    "W2_to_cluster_barycenter": ":.7f"
                },
            )

            st.plotly_chart(
                _style(fig, 470),
                width="stretch",
            )

            st.subheader("Market-to-Barycenter Distance Records")
            st.dataframe(
                md.sort_values(
                    ["cluster", "W2_to_cluster_barycenter"]
                ),
                width="stretch",
                hide_index=True,
            )

            st.download_button(
                "Download filtered market distances",
                data=md.to_csv(index=False).encode("utf-8"),
                file_name="mfdl_wasserstein_market_distances.csv",
                mime="text/csv",
                key="download_wasserstein_market_distances",
            )

        else:
            st.warning(
                "Market distance artifact does not contain the expected fields."
            )
    else:
        st.info("Market-to-barycenter distance artifact unavailable.")

    if cluster_matrix is not None:
        st.subheader("Cluster-Level Wasserstein Distance Matrix")
        _render_heatmap(
            cluster_matrix,
            "Distance Between Cluster Barycenters",
            "W2",
        )

    # -------------------------------------------------------------------------
    # Section 3: Distributional barycenters
    # -------------------------------------------------------------------------

    st.divider()
    st.header("3. Distributional Barycenter Profiles")

    quantiles = prepare_barycenter_quantiles(barycenter_quantiles)

    if quantiles is not None:

        fig = go.Figure()

        if "cluster_1" in quantiles.columns:
            fig.add_trace(
                go.Scatter(
                    x=quantiles["probability_midpoint"],
                    y=quantiles["cluster_1"],
                    mode="lines",
                    name="Cluster 1 barycenter",
                    line=dict(width=2),
                )
            )

        if "cluster_2" in quantiles.columns:
            fig.add_trace(
                go.Scatter(
                    x=quantiles["probability_midpoint"],
                    y=quantiles["cluster_2"],
                    mode="lines",
                    name="Cluster 2 barycenter",
                    line=dict(width=2),
                )
            )

        fig.update_layout(
            title="Cluster Barycenter Quantile Functions",
            xaxis_title="Cumulative probability",
            yaxis_title="Return quantile",
            hovermode="x unified",
        )

        st.plotly_chart(
            _style(fig, 520),
            width="stretch",
        )

        st.caption(
            "The plotted values are the saved cluster barycenter quantiles. "
            "The probability coordinate is the midpoint of each saved "
            "probability interval."
        )

    else:
        st.info("Cluster barycenter quantile artifact unavailable.")

    # -------------------------------------------------------------------------
    # Section 4: Regime-level distributional geometry
    # -------------------------------------------------------------------------

    st.divider()
    st.header("4. Regime-Level Distributional Characteristics")

    if regime_characteristics is not None and not regime_characteristics.empty:

        rc = regime_characteristics.copy()

        numeric_cols = [
            "mean_quantile",
            "daily_dispersion",
            "annualized_dispersion",
            "lower_quantile",
            "upper_quantile",
            "quantile_range",
        ]

        for col in numeric_cols:
            if col in rc.columns:
                rc[col] = pd.to_numeric(rc[col], errors="coerce")

        left, right = st.columns(2)

        with left:
            if {
                "regime",
                "annualized_dispersion",
            }.issubset(rc.columns):

                fig = px.bar(
                    rc,
                    x="regime",
                    y="annualized_dispersion",
                    color="regime",
                    title="Annualised Regime Dispersion",
                    labels={
                        "regime": "Regime",
                        "annualized_dispersion": "Annualised dispersion",
                    },
                )

                st.plotly_chart(
                    _style(fig, 400),
                    width="stretch",
                )

        with right:
            if {
                "regime",
                "lower_quantile",
                "upper_quantile",
            }.issubset(rc.columns):

                fig = go.Figure()

                fig.add_trace(
                    go.Bar(
                        x=rc["regime"].astype(str),
                        y=rc["upper_quantile"],
                        name="Upper quantile",
                    )
                )

                fig.add_trace(
                    go.Bar(
                        x=rc["regime"].astype(str),
                        y=rc["lower_quantile"],
                        name="Lower quantile",
                    )
                )

                fig.update_layout(
                    barmode="group",
                    title="Regime Quantile Boundaries",
                    xaxis_title="Regime",
                    yaxis_title="Return quantile",
                )

                st.plotly_chart(
                    _style(fig, 400),
                    width="stretch",
                )

        st.subheader("Regime Characteristics Table")
        st.dataframe(rc, width="stretch", hide_index=True)

    else:
        st.info("Regime barycenter characteristics unavailable.")

    # -------------------------------------------------------------------------
    # Section 5: Calibrated barycenter risk
    # -------------------------------------------------------------------------

    st.divider()
    st.header("5. Calibrated Barycenter Risk")

    if calibrated_risk is not None and not calibrated_risk.empty:

        risk = calibrated_risk.copy()

        for col in ["regime", "confidence", "var", "expected_shortfall"]:
            if col in risk.columns:
                risk[col] = pd.to_numeric(risk[col], errors="coerce")

        if {
            "regime",
            "confidence",
            "var",
            "expected_shortfall",
        }.issubset(risk.columns):

            regimes = sorted(risk["regime"].dropna().unique().tolist())

            selected_regimes = st.multiselect(
                "Risk regimes",
                options=regimes,
                default=regimes,
                key="wasserstein_geometry_risk_regimes",
            )

            risk = risk[risk["regime"].isin(selected_regimes)]

            risk_long = risk.melt(
                id_vars=["regime", "confidence"],
                value_vars=["var", "expected_shortfall"],
                var_name="risk_measure",
                value_name="risk_value",
            )

            risk_long["risk_measure"] = risk_long[
                "risk_measure"
            ].map({
                "var": "Value at Risk",
                "expected_shortfall": "Expected Shortfall",
            })

            fig = px.bar(
                risk_long,
                x="confidence",
                y="risk_value",
                color="risk_measure",
                facet_col="regime",
                barmode="group",
                title="Calibrated VaR and Expected Shortfall by Regime",
                labels={
                    "confidence": "Confidence level",
                    "risk_value": "Risk measure",
                    "risk_measure": "Measure",
                },
            )

            st.plotly_chart(
                _style(fig, 460),
                width="stretch",
            )

            st.dataframe(
                risk.sort_values(["regime", "confidence"]),
                width="stretch",
                hide_index=True,
            )

        else:
            st.warning(
                "Calibrated risk artifact does not contain the expected fields."
            )

    else:
        st.info("Calibrated barycenter risk artifact unavailable.")

    # -------------------------------------------------------------------------
    # Section 6: Temporal Wasserstein drift
    # -------------------------------------------------------------------------

    st.divider()
    st.header("6. Temporal Wasserstein Distributional Drift")

    drift = prepare_drift_data(drift_data, selected_markets)

    if drift is not None and not drift.empty:

        fig = px.line(
            drift,
            x="current_window_end",
            y="wasserstein_1_drift",
            color="market",
            title="Temporal Wasserstein-1 Distributional Drift",
            labels={
                "current_window_end": "Window end",
                "wasserstein_1_drift": "Wasserstein-1 drift",
                "market": "Market",
            },
        )

        st.plotly_chart(
            _style(fig, 470),
            width="stretch",
        )

        with st.expander("Inspect temporal drift observations"):
            st.dataframe(
                drift,
                width="stretch",
                hide_index=True,
            )

        st.download_button(
            "Download filtered drift observations",
            data=drift.to_csv(index=False).encode("utf-8"),
            file_name="mfdl_wasserstein_distributional_drift.csv",
            mime="text/csv",
            key="download_wasserstein_drift",
        )

    else:
        st.info("Temporal drift artifact unavailable for the selected markets.")

    # -------------------------------------------------------------------------
    # Section 7: Tail decomposition
    # -------------------------------------------------------------------------

    st.divider()
    st.header("7. Wasserstein Tail-Cost Decomposition")

    tail = prepare_tail_decomposition(
        tail_decomposition,
        selected_markets,
    )

    if tail is not None and not tail.empty:

        market_options = sorted(tail["market"].dropna().unique())

        selected_tail_market = st.selectbox(
            "Market for tail decomposition",
            options=market_options,
            key="wasserstein_geometry_tail_market",
        )

        tail_market = tail[
            tail["market"] == selected_tail_market
        ].copy()

        if "sample" in tail_market.columns:
            samples = sorted(
                tail_market["sample"].dropna().astype(str).unique()
            )

            selected_sample = st.selectbox(
                "Sample",
                options=samples,
                key="wasserstein_geometry_tail_sample",
            )

            tail_market = tail_market[
                tail_market["sample"].astype(str) == selected_sample
            ]

        tail_long = tail_market.melt(
            id_vars=["window_end"],
            value_vars=[
                "lower_tail_share",
                "central_share",
                "upper_tail_share",
            ],
            var_name="component",
            value_name="cost_share",
        )

        tail_long["component"] = tail_long["component"].map({
            "lower_tail_share": "Lower-tail cost",
            "central_share": "Central cost",
            "upper_tail_share": "Upper-tail cost",
        })

        fig = px.area(
            tail_long,
            x="window_end",
            y="cost_share",
            color="component",
            title=f"Wasserstein Cost Decomposition — {selected_tail_market}",
            labels={
                "window_end": "Window end",
                "cost_share": "Share of total cost",
                "component": "Distributional component",
            },
        )

        st.plotly_chart(
            _style(fig, 440),
            width="stretch",
        )

        st.caption(
            "Tail-cost shares describe the decomposition recorded in the "
            "project artifact. They are not probabilities of a future loss."
        )

    else:
        st.info("Tail-decomposition artifact unavailable.")

    # -------------------------------------------------------------------------
    # Methodological note
    # -------------------------------------------------------------------------

    st.divider()
    st.subheader("Methodological Notes")

    st.markdown(
        """
        - Wasserstein distances compare probability distributions rather
          than only their means or variances.
        - The Wasserstein-1 and Wasserstein-2 matrices are displayed using
          their saved project estimates.
        - Cluster barycenters represent distributional reference objects
          associated with the saved clustering output.
        - Regime-conditioned VaR and Expected Shortfall are displayed from
          the saved calibrated-risk artifact.
        - Temporal drift and tail decomposition are descriptive views of
          the saved analytical outputs.
        - This dashboard is read-only: it does not retrain models, refit
          clusters, or overwrite analytical outputs.
        """
    )

    st.caption(
        "MFDL-Finance | Wasserstein Geometry | "
        "Interactive analytical dashboard"
    )


# Backward-compatible short name for application routing.
render_page = render_wasserstein_geometry
