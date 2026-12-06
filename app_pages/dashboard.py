import pandas as pd
import streamlit as st

from ui.charts import render_district_price_chart, render_market_price_trend
from ui.components import get_selected_land, render_risk_badge
from utils.helpers import format_currency


def render(data: pd.DataFrame) -> None:
    selected_land = get_selected_land(data)

    st.subheader("Portfolio overview")
    st.caption("A snapshot of the records and price data available in this learning dataset.")

    metrics = [
        ("Total land records", f"{len(data):,}", None),
        ("Districts covered", f"{data['District'].nunique():,}", None),
        (
            "Average price per sqft",
            format_currency(data["Price_Per_Sqft_2026"].mean(), 2),
            "Mean recorded 2026 price per sqft across all dataset records.",
        ),
    ]
    if selected_land is not None:
        metrics.append(
            (
                "Selected land risk",
                str(selected_land["Risk_Category"]),
                "Risk category from the selected dataset record.",
            )
        )

    with st.grid(len(metrics), min_column_width=180):
        for label, value, help_text in metrics:
            st.metric(label, value, border=True, help=help_text)

    if selected_land is not None:
        st.markdown("#### Selected record")
        record_columns = st.columns([1.2, 1, 1, 1])
        with record_columns[0]:
            st.markdown(f"**{selected_land['Land_ID']} · {selected_land['Area']}**")
            st.caption(str(selected_land["District"]))
        with record_columns[1]:
            st.metric(
                "Recorded price / sqft",
                format_currency(selected_land["Price_Per_Sqft_2026"], 2),
            )
        with record_columns[2]:
            st.metric(
                "Recorded land value",
                format_currency(selected_land["Total_Land_Value_2026"]),
            )
        with record_columns[3]:
            render_risk_badge(selected_land["Risk_Category"])

    chart_columns = st.columns([1.3, 1])
    with chart_columns[0]:
        render_market_price_trend(data)
    with chart_columns[1]:
        render_district_price_chart(data)

    st.caption(
        "All values describe the bundled dataset; they do not establish land ownership, listing status, or sale availability."
    )
