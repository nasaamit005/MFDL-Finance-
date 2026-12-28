import streamlit as st


def render_metric_card(label, value, caption=""):
    """Render one reusable dashboard metric card."""

    st.markdown(
        f"""
        <div class="mfdl-card">
            <div class="mfdl-card-label">{label}</div>
            <div class="mfdl-card-value">{value}</div>
            <div class="mfdl-card-caption">{caption}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
