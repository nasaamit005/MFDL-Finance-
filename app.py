
import streamlit as st

from dashboard.config import (
    APP_NAME,
    APP_SUBTITLE,
    APP_DESCRIPTION,
    NAVIGATION,
    PROJECT_ROOT,
)

from dashboard.styles.theme import apply_theme
from dashboard.pages.overview import render_overview
from dashboard.pages.market_explorer import render_market_explorer
from dashboard.pages.wasserstein_geometry import render_wasserstein_geometry
from dashboard.pages.regime_detection import render_regime_detection
from dashboard.pages.volatility_forecasting import render_volatility_forecasting
from dashboard.pages.distributional_analytics import render_distributional_analytics
from dashboard.pages.placeholders import render_placeholder
from dashboard.pages.quantitative_risk import render_quantitative_risk
from dashboard.pages.model_benchmarking import render_model_benchmarking
from dashboard.pages.validation_centre import render_validation_centre
from dashboard.components.filters import render_global_filters


# =============================================================================
# APPLICATION CONFIGURATION
# =============================================================================

st.set_page_config(
    page_title="MFDL-Finance | Global Financial Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_theme()


# =============================================================================
# SIDEBAR AND GLOBAL NAVIGATION
# =============================================================================

with st.sidebar:

    st.markdown(
        """
        <div class="mfdl-brand">MFDL<span>-Finance</span></div>
        <div class="mfdl-subtitle">
            Distributional Financial Analytics
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.markdown("#### WORKSPACE NAVIGATION")

    selected_page = st.radio(
        "Navigate",
        options=NAVIGATION,
        index=0,
        label_visibility="collapsed",
        key="mfdl_navigation",
    )

    global_filters = render_global_filters()
    st.session_state["mfdl_global_filters"] = global_filters

    st.divider()

    st.markdown("#### PROJECT STATUS")

    st.caption("Project data root")
    st.code(str(PROJECT_ROOT), language=None)

    st.markdown(
        '<span class="mfdl-status">READ-ONLY ANALYTICS</span>',
        unsafe_allow_html=True,
    )

    st.divider()

    st.caption(
        "MFDL-Finance\n"
        "Quantitative Finance Platform"
    )


# =============================================================================
# MAIN CONTENT ROUTING
# =============================================================================

if selected_page == "Executive Overview":

    render_overview()

elif selected_page == "Global Market Explorer":

    render_market_explorer()

elif selected_page == "Distributional Analytics":

    render_distributional_analytics()

elif selected_page == "Wasserstein Geometry":
    render_wasserstein_geometry()
elif selected_page == "Regime Detection":
    render_regime_detection()
elif selected_page == "Volatility Forecasting":
    render_volatility_forecasting()
elif selected_page == "Quantitative Risk":
    render_quantitative_risk()
elif selected_page == "Model Benchmarking":
    render_model_benchmarking()
elif selected_page == "Validation & Data Centre":
    render_validation_centre()
else:
    render_placeholder(selected_page)


# =============================================================================
# APPLICATION FOOTER
# =============================================================================

st.divider()

st.caption(
    "MFDL-Finance | Mathematical Foundations of Distributional Learning "
    "for Financial Markets | Interactive Project Dashboard"
)
