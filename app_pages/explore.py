import pandas as pd
import streamlit as st

from ui.components import get_selected_land_context, render_land_details
from utils.helpers import format_currency
from utils.land_filters import filter_land_records


def _select_land_record() -> None:
    selected_rows = st.session_state["land_records_table"]["selection"]["rows"]
    if selected_rows:
        row_index = selected_rows[0]
        land_ids = st.session_state["land_records_table_ids"]
        if not 0 <= row_index < len(land_ids):
            st.error("Could not match the selected table row to a land record.")
            return
        st.session_state["selected_land_id"] = land_ids[row_index]
        st.session_state["selected_land_input"] = land_ids[row_index]


def _render_land_filters(data: pd.DataFrame) -> None:
    districts = ["All districts", *sorted(data["District"].dropna().unique().tolist())]
    budget_ceiling = int(data["Total_Land_Value_2026"].max())
    st.session_state.setdefault("district_filter", districts[0])
    st.session_state.setdefault("max_budget", None)
    st.session_state.setdefault("record_search", "")
    st.session_state.setdefault("selected_land_id", None)

    if st.session_state["district_filter"] not in districts:
        st.session_state["district_filter"] = districts[0]
    if "district_filter_input" not in st.session_state:
        st.session_state["district_filter_input"] = st.session_state["district_filter"]

    budget = st.session_state["max_budget"]
    if budget is not None and not 0 <= budget <= budget_ceiling:
        st.session_state["max_budget"] = None
    if "max_budget_input" not in st.session_state:
        st.session_state["max_budget_input"] = st.session_state["max_budget"]
    if "record_search_input" not in st.session_state:
        st.session_state["record_search_input"] = st.session_state["record_search"]

    filter_columns = st.columns([1.15, 1.1, 1.45, 1.25])
    with filter_columns[0]:
        st.selectbox("District", districts, key="district_filter_input")
    with filter_columns[1]:
        st.number_input(
            "Maximum budget (₹)",
            min_value=0,
            max_value=budget_ceiling,
            step=100_000,
            value=None,
            placeholder="Enter your maximum budget",
            key="max_budget_input",
        )
    with filter_columns[2]:
        st.text_input(
            "Search records",
            placeholder="Search by land ID, area, or land type",
            type="search",
            key="record_search_input",
        )

    st.session_state["district_filter"] = st.session_state["district_filter_input"]
    st.session_state["max_budget"] = st.session_state["max_budget_input"]
    st.session_state["record_search"] = st.session_state["record_search_input"]

    filtered_records = filter_land_records(
        data,
        district=st.session_state["district_filter"],
        max_budget=st.session_state.get("max_budget"),
        query=st.session_state.get("record_search", ""),
    )
    land_ids = filtered_records["Land_ID"].astype(str).tolist()
    if land_ids:
        if st.session_state["selected_land_id"] not in land_ids:
            st.session_state["selected_land_id"] = None
        if (
            "selected_land_input" not in st.session_state
            or st.session_state["selected_land_input"] not in land_ids
        ):
            st.session_state["selected_land_input"] = st.session_state["selected_land_id"]
        with filter_columns[3]:
            st.selectbox(
                "Selected land record",
                land_ids,
                index=None,
                placeholder="Select a land record",
                key="selected_land_input",
            )
        st.session_state["selected_land_id"] = st.session_state["selected_land_input"]
    else:
        st.session_state["selected_land_id"] = None
        st.session_state["selected_land_input"] = None
        with filter_columns[3]:
            st.selectbox(
                "Selected land record",
                ["No matching records"],
                disabled=True,
                key="empty_land_selection",
            )

    st.caption(
        "Learning dataset only. Records are not independently verified, and sale availability is not recorded."
    )


def render(data: pd.DataFrame) -> None:
    _render_land_filters(data)
    records = filter_land_records(
        data,
        district=st.session_state.get("district_filter", "All districts"),
        max_budget=st.session_state.get("max_budget"),
        query=st.session_state.get("record_search", ""),
    )

    st.subheader("Land records")
    st.caption(
        f"{len(records):,} dataset records match the current filters. "
        "Select any row to see its details below, or choose an ID from the selector above."
    )

    if records.empty:
        st.info("No records match these filters. Try a broader search or a higher budget.")
        return

    with st.container(border=True):
        st.session_state["land_records_table_ids"] = (
            records["Land_ID"].astype(str).tolist()
        )
        st.dataframe(
            records[
                [
                    "Land_ID",
                    "District",
                    "Area",
                    "Land_Type",
                    "Land_Size_Sqft",
                    "Price_Per_Sqft_2026",
                    "Total_Land_Value_2026",
                    "Risk_Category",
                ]
            ].rename(
                columns={
                    "Land_ID": "Land ID",
                    "District": "District",
                    "Area": "Area",
                    "Land_Type": "Land type",
                    "Land_Size_Sqft": "Size (sqft)",
                    "Price_Per_Sqft_2026": "Price / sqft (2026)",
                    "Total_Land_Value_2026": "Total value (2026)",
                    "Risk_Category": "Investment risk",
                }
            ),
            hide_index=True,
            height=420,
            column_config={
                "Price / sqft (2026)": st.column_config.NumberColumn(
                    format="₹%.2f"
                ),
                "Total value (2026)": st.column_config.NumberColumn(
                    format="₹%.0f"
                ),
                "Size (sqft)": st.column_config.NumberColumn(format="localized"),
            },
            key="land_records_table",
            on_select=_select_land_record,
            selection_mode="single-row",
            alt="LandWise dataset records matching the selected district, budget, and search",
        )

    selected_land, prediction = get_selected_land_context(data)
    if selected_land is None:
        return

    land_id = str(selected_land["Land_ID"])
    render_land_details(selected_land, prediction)

    st.caption(
        f"Selected record: {land_id} · recorded 2026 price "
        f"{format_currency(selected_land['Price_Per_Sqft_2026'], 2)} per sqft. "
        "Sale availability is not included in the dataset."
    )
