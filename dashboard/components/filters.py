
from __future__ import annotations

from datetime import date
import streamlit as st
import pandas as pd

from dashboard.data import load_core_returns
from dashboard.config import MARKETS


RETURN_OPTIONS = {
    "Logarithmic Returns": "Log_Return",
    "Simple Returns": "Simple_Return",
}


def render_global_filters() -> dict:
    """
    Render shared market, date and return-measure filters
    in the Streamlit sidebar.

    Returns a dictionary that can be shared by all dashboard pages.
    """

    returns = load_core_returns()

    available_markets = sorted(
        returns["Country"].dropna().astype(str).unique().tolist()
    )

    # Use the actual available market names rather than assuming
    # that every configured market exists in the data.
    market_options = [
        market for market in MARKETS
        if market in available_markets
    ]

    for market in available_markets:
        if market not in market_options:
            market_options.append(market)

    dates = pd.to_datetime(
        returns["Date"],
        errors="coerce",
    ).dropna()

    if dates.empty:
        raise ValueError(
            "No valid dates are available in the processed returns file."
        )

    minimum_date = dates.min().date()
    maximum_date = dates.max().date()

    with st.sidebar:

        st.divider()

        st.markdown("#### GLOBAL FILTERS")

        selected_markets = st.multiselect(
            "Financial markets",
            options=market_options,
            default=market_options,
            key="mfdl_global_markets",
            help="Select one or more financial markets.",
        )

        selected_dates = st.date_input(
            "Observation period",
            value=(minimum_date, maximum_date),
            min_value=minimum_date,
            max_value=maximum_date,
            key="mfdl_global_date_range",
            help="Select the date interval for the analysis.",
        )

        return_label = st.selectbox(
            "Return measure",
            options=list(RETURN_OPTIONS.keys()),
            index=0,
            key="mfdl_global_return_measure",
        )

        return_column = RETURN_OPTIONS[return_label]

        # Streamlit may return a single date or a tuple
        # depending on the user's selection.
        if isinstance(selected_dates, (tuple, list)):

            if len(selected_dates) == 2:
                start_date, end_date = selected_dates

            elif len(selected_dates) == 1:
                start_date = selected_dates[0]
                end_date = selected_dates[0]

            else:
                start_date = minimum_date
                end_date = maximum_date

        else:
            start_date = selected_dates
            end_date = selected_dates

        if start_date is None:
            start_date = minimum_date

        if end_date is None:
            end_date = maximum_date

        if start_date > end_date:
            start_date, end_date = end_date, start_date

        st.caption(
            f"{len(selected_markets)} of "
            f"{len(market_options)} markets selected"
        )

        st.caption(
            f"{start_date:%d %b %Y} — {end_date:%d %b %Y}"
        )

    filters = {
        "markets": list(selected_markets),
        "date_start": start_date,
        "date_end": end_date,
        "return_column": return_column,
        "return_label": return_label,
    }

    return filters


def apply_return_filters(
    frame: pd.DataFrame,
    filters: dict,
) -> pd.DataFrame:
    """
    Apply shared market and date filters to a returns DataFrame.

    Returns a new DataFrame and does not modify the input.
    """

    required = {
        "Date",
        "Country",
        "Simple_Return",
        "Log_Return",
    }

    missing = required.difference(frame.columns)

    if missing:
        raise ValueError(
            f"Cannot apply return filters. Missing columns: {sorted(missing)}"
        )

    result = frame.copy()

    result["Date"] = pd.to_datetime(
        result["Date"],
        errors="coerce",
    )

    markets = filters.get("markets", [])

    if markets:
        result = result[
            result["Country"].isin(markets)
        ]

    else:
        result = result.iloc[0:0]

    start_date = pd.Timestamp(filters["date_start"])
    end_date = pd.Timestamp(filters["date_end"])

    result = result[
        result["Date"].between(
            start_date,
            end_date,
            inclusive="both",
        )
    ]

    return result.sort_values(
        ["Country", "Date"]
    ).reset_index(drop=True)
