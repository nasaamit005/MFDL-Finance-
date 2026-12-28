
from __future__ import annotations

import plotly.graph_objects as go
import streamlit as st

from dashboard.config import COLORS


def apply_chart_theme(
    figure: go.Figure,
    title: str | None = None,
    height: int = 430,
) -> go.Figure:
    """
    Apply the common MFDL-Finance Plotly visual system.
    """

    figure.update_layout(
        title={
            "text": title or "",
            "x": 0.02,
            "xanchor": "left",
            "font": {
                "size": 17,
                "color": COLORS["text"],
            },
        },
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={
            "family": "Inter, Arial, sans-serif",
            "color": COLORS["text"],
            "size": 12,
        },
        height=height,
        margin={
            "l": 55,
            "r": 25,
            "t": 65,
            "b": 55,
        },
        legend={
            "orientation": "h",
            "yanchor": "bottom",
            "y": 1.02,
            "xanchor": "right",
            "x": 1,
        },
        hoverlabel={
            "bgcolor": COLORS["surface_alt"],
            "font_color": COLORS["text"],
        },
    )

    figure.update_xaxes(
        showgrid=True,
        gridcolor="rgba(145,160,184,0.12)",
        zeroline=False,
        linecolor=COLORS["border"],
    )

    figure.update_yaxes(
        showgrid=True,
        gridcolor="rgba(145,160,184,0.12)",
        zeroline=False,
        linecolor=COLORS["border"],
    )

    return figure


def render_chart(
    figure: go.Figure,
    title: str | None = None,
    height: int = 430,
    key: str | None = None,
):
    """
    Apply the shared chart theme and render an interactive Plotly figure.
    """

    themed_figure = apply_chart_theme(
        figure=figure,
        title=title,
        height=height,
    )

    st.plotly_chart(
        themed_figure,
        width="stretch",
        key=key,
        config={
            "displaylogo": False,
            "responsive": True,
            "scrollZoom": True,
        },
    )
