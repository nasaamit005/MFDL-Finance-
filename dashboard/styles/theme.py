import streamlit as st

from dashboard.config import COLORS


def apply_theme():
    """Apply the MFDL-Finance visual design system."""

    st.markdown(
        f"""
        <style>

        @import url(
            'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        :root {{
            --mfdl-background: {COLORS["background"]};
            --mfdl-surface: {COLORS["surface"]};
            --mfdl-surface-alt: {COLORS["surface_alt"]};
            --mfdl-border: {COLORS["border"]};
            --mfdl-text: {COLORS["text"]};
            --mfdl-muted: {COLORS["muted"]};
            --mfdl-accent: {COLORS["accent"]};
            --mfdl-success: {COLORS["success"]};
        }}

        html, body, [class*="css"] {{
            font-family: 'Inter', sans-serif;
        }}

        .stApp {{
            background:
                radial-gradient(
                    circle at 85% 0%,
                    rgba(54, 112, 175, 0.13),
                    transparent 35%
                ),
                var(--mfdl-background);
            color: var(--mfdl-text);
        }}

        [data-testid="stHeader"] {{
            background: rgba(11, 16, 32, 0.88);
        }}

        [data-testid="stSidebar"] {{
            background: #0D1525;
            border-right: 1px solid var(--mfdl-border);
        }}

        [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
            color: var(--mfdl-muted);
        }}

        h1, h2, h3 {{
            color: var(--mfdl-text) !important;
            letter-spacing: -0.035em;
        }}

        .mfdl-brand {{
            font-size: 1.42rem;
            font-weight: 800;
            letter-spacing: -0.055em;
            color: var(--mfdl-text);
            margin-bottom: 0.15rem;
        }}

        .mfdl-brand span {{
            color: var(--mfdl-accent);
        }}

        .mfdl-eyebrow {{
            color: var(--mfdl-accent);
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.14em;
            text-transform: uppercase;
            margin-bottom: 0.55rem;
        }}

        .mfdl-subtitle {{
            color: var(--mfdl-muted);
            font-size: 0.91rem;
            line-height: 1.65;
        }}

        .mfdl-hero {{
            padding: 1.8rem 1.9rem;
            border: 1px solid var(--mfdl-border);
            border-radius: 18px;
            background:
                linear-gradient(
                    120deg,
                    rgba(34, 67, 106, 0.42),
                    rgba(18, 26, 43, 0.94)
                );
            margin: 0.7rem 0 1.4rem 0;
        }}

        .mfdl-hero-title {{
            color: var(--mfdl-text);
            font-size: clamp(1.7rem, 3vw, 2.5rem);
            font-weight: 800;
            line-height: 1.2;
            letter-spacing: -0.055em;
            margin: 0.25rem 0 0.7rem 0;
        }}

        .mfdl-card {{
            background: var(--mfdl-surface);
            border: 1px solid var(--mfdl-border);
            border-radius: 14px;
            padding: 1.05rem 1.15rem;
            min-height: 115px;
        }}

        .mfdl-card-label {{
            color: var(--mfdl-muted);
            font-size: 0.77rem;
            font-weight: 600;
            margin-bottom: 0.55rem;
        }}

        .mfdl-card-value {{
            color: var(--mfdl-text);
            font-size: 1.75rem;
            font-weight: 800;
            letter-spacing: -0.045em;
        }}

        .mfdl-card-caption {{
            color: var(--mfdl-muted);
            font-size: 0.72rem;
            margin-top: 0.3rem;
        }}

        .mfdl-section-label {{
            color: var(--mfdl-muted);
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            text-transform: uppercase;
            margin: 1.4rem 0 0.65rem 0;
        }}

        .mfdl-status {{
            display: inline-block;
            color: var(--mfdl-success);
            background: rgba(54, 201, 149, 0.10);
            border: 1px solid rgba(54, 201, 149, 0.24);
            border-radius: 20px;
            padding: 0.25rem 0.65rem;
            font-size: 0.72rem;
            font-weight: 700;
        }}

        div[data-testid="stMetric"] {{
            background: var(--mfdl-surface);
            border: 1px solid var(--mfdl-border);
            border-radius: 13px;
            padding: 0.85rem 1rem;
        }}

        div[data-testid="stMetricLabel"] {{
            color: var(--mfdl-muted);
        }}

        div[data-testid="stMetricValue"] {{
            color: var(--mfdl-text);
        }}

        div[data-testid="stButton"] button {{
            border-radius: 9px;
            font-weight: 600;
        }}

        div[data-testid="stDataFrame"] {{
            border: 1px solid var(--mfdl-border);
            border-radius: 12px;
        }}

        .block-container {{
            padding-top: 1.7rem;
            padding-bottom: 3rem;
            max-width: 1600px;
        }}

        @media (max-width: 768px) {{
            .mfdl-hero {{
                padding: 1.2rem;
            }}

            .mfdl-card {{
                min-height: 100px;
            }}
        }}

        </style>
        """,
        unsafe_allow_html=True,
    )
