import pandas as pd
import streamlit as st

from ui.charts import render_selected_price_history
from ui.components import get_selected_land_context
from utils.helpers import format_currency


def render(data: pd.DataFrame) -> None:
    selected_land, prediction = get_selected_land_context(data)

    st.subheader("Historical prices and model estimate")
    st.caption(
        "Recorded prices are dataset values. The machine-learning output is an estimate, not a confirmed asking price."
    )

    if selected_land is None:
        st.info("Select a matching land record in the filters above to view its analysis.")
        return

    district_average = data.loc[
        data["District"] == selected_land["District"], "Price_Per_Sqft_2026"
    ].mean()
    selected_price = float(selected_land["Price_Per_Sqft_2026"])
    relative_difference = (
        (selected_price - district_average) / district_average * 100
        if district_average
        else 0
    )

    comparison_columns = st.columns(3)
    comparison_columns[0].metric(
        "Selected record · 2026",
        format_currency(selected_price, 2),
        f"{relative_difference:+.1f}% vs district mean",
        delta_color="off",
        help="Comparison is against the mean recorded 2026 price for this district in the dataset.",
    )
    comparison_columns[1].metric(
        f"{selected_land['District']} average · 2026",
        format_currency(district_average, 2),
        help="Mean recorded price per sqft in the selected district.",
    )
    comparison_columns[2].metric(
        "ML estimate · 2026",
        format_currency(prediction, 2) if prediction is not None else "Unavailable",
        help="Model estimate based on the selected record's 2022–2025 price history.",
    )

    render_selected_price_history(
        selected_land, prediction, key="selected_land_price_history"
    )
