import streamlit as st


PAGE_DETAILS = {
    "Global Market Explorer": (
        "Explore the eight financial markets, return histories "
        "and market-level comparisons."
    ),
    "Distributional Analytics": (
        "Inspect empirical distributions, quantile profiles, "
        "tail characteristics and distributional summaries."
    ),
    "Wasserstein Geometry": (
        "Explore Wasserstein distances, distributional geometry "
        "and market-level distance structures."
    ),
    "Regime Detection": (
        "Analyse distributional regimes, occupancy, structural changes "
        "and transition dynamics."
    ),
    "Volatility Forecasting": (
        "Compare volatility models, forecast performance and "
        "market-specific evaluation results."
    ),
    "Quantitative Risk": (
        "Explore Value at Risk, Expected Shortfall and "
        "regime-conditioned financial risk."
    ),
    "Model Benchmarking": (
        "Compare model families, evaluation criteria and "
        "robustness results."
    ),
    "Validation & Data Centre": (
        "Inspect project metadata, validation outputs, "
        "data integrity and computational artifacts."
    ),
}


def render_placeholder(page_name):

    description = PAGE_DETAILS.get(
        page_name,
        "Explore MFDL-Finance analytical outputs."
    )

    st.markdown(
        f"""
        <div class="mfdl-eyebrow">MFDL-FINANCE ANALYTICS</div>
        <div class="mfdl-hero">
            <div class="mfdl-hero-title">{page_name}</div>
            <div class="mfdl-subtitle">{description}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.info(
        "This page is part of the professional dashboard architecture. "
        "Its schema-specific analytical components will be implemented "
        "and validated in the next development phases."
    )
