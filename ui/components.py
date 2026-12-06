from html import escape
from typing import Any

import pandas as pd
import streamlit as st

from services.prediction_service import predict_price_per_sqft
from utils.helpers import format_currency, format_distance, format_land_size


def render_hero(title: str, description: str) -> None:
    st.html(
        f"""
        <style>
        .lw-hero {{
            background: color-mix(in srgb, currentColor 4%, transparent);
            border: 1px solid color-mix(in srgb, currentColor 18%, transparent);
            border-left: 4px solid #0f766e;
            border-radius: 14px;
            margin: 0.6rem 0 1.25rem;
            padding: 1.7rem 2rem;
            color: inherit;
        }}
        .lw-hero-kicker {{
            color: inherit;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.12em;
            margin: 0 0 0.6rem;
            text-transform: uppercase;
        }}
        .lw-hero h1 {{
            color: inherit;
            font-size: clamp(1.8rem, 3.2vw, 2.7rem);
            font-weight: 650;
            letter-spacing: -0.035em;
            line-height: 1.12;
            margin: 0;
        }}
        .lw-hero-copy {{
            color: inherit;
            font-size: 1rem;
            line-height: 1.6;
            margin: 0.65rem 0 0;
            max-width: 760px;
            opacity: 0.78;
        }}
        @media (max-width: 640px) {{
            .lw-hero {{ padding: 1.25rem 1.1rem; }}
        }}
        </style>
        <section class="lw-hero">
            <p class="lw-hero-kicker">LandWise · Investment intelligence</p>
            <h1>{escape(title)}</h1>
            <p class="lw-hero-copy">{escape(description)}</p>
        </section>
        """
    )


def get_selected_land(data: pd.DataFrame) -> pd.Series | None:
    selected_id = st.session_state.get("selected_land_id")
    if selected_id is None:
        return None

    selected = data[data["Land_ID"].astype(str) == str(selected_id)]
    return None if selected.empty else selected.iloc[0]


def get_selected_land_context(
    data: pd.DataFrame,
) -> tuple[pd.Series | None, float | None]:
    record = get_selected_land(data)
    if record is None:
        return None, None

    try:
        prediction = predict_price_per_sqft(record)
    except (FileNotFoundError, OSError, RuntimeError, ValueError) as error:
        st.error(f"The price estimate could not be calculated: {error}")
        return record, None
    return record, prediction


def render_risk_badge(risk: Any) -> None:
    label = str(risk)
    normalized = label.casefold()
    if "low" in normalized:
        severity = "low"
        icon = ":material/check_circle:"
    elif "high" in normalized:
        severity = "high"
        icon = ":material/warning:"
    elif "medium" in normalized or "moderate" in normalized:
        severity = "medium"
        icon = ":material/info:"
    else:
        severity = "unknown"
        icon = ":material/help:"
    icon_name = icon.removeprefix(":material/").removesuffix(":")
    st.html(
        f"""
        <span class="lw-risk-badge lw-risk-{severity}" role="status">
            <span class="lw-risk-icon" aria-hidden="true">{icon_name}</span>
            <span>Investment risk: {escape(label)}</span>
        </span>
        """
    )


def render_land_details(record: pd.Series, prediction: float | None) -> None:
    land_id = str(record["Land_ID"])
    with st.container(border=True):
        st.subheader(f"{land_id} · {record['Area']}")
        st.caption(
            f"{record['District']} · {record['Land_Type']} · "
            "Dataset record; sale availability is unconfirmed."
        )
        render_risk_badge(record["Risk_Category"])

        with st.grid(4, min_column_width=170):
            st.metric("Land size", format_land_size(record["Land_Size_Sqft"]))
            st.metric(
                "Recorded price / sqft (2026)",
                format_currency(record["Price_Per_Sqft_2026"], 2),
            )
            st.metric(
                "Recorded total value (2026)",
                format_currency(record["Total_Land_Value_2026"]),
            )
            st.metric(
                "ML estimate / sqft",
                format_currency(prediction, 2) if prediction is not None else "Unavailable",
                help="Model estimate based on the record's 2022–2025 price history.",
            )

        details = {
            "Land ID": land_id,
            "District": str(record["District"]),
            "Area": str(record["Area"]),
            "Land type": str(record["Land_Type"]),
            "Land-use zoning": str(record["Land_Use_Zoning"]),
            "Road access": str(record["Road_Access"]),
            "Water availability": str(record["Water_Availability"]),
            "Electricity availability": str(record["Electricity_Availability"]),
            "Approval status": str(record["Land_Approval_Status"]),
            "Investment risk": str(record["Risk_Category"]),
            "Flood risk": str(record["Flood_Risk"]),
            "Hospital distance": format_distance(record["Hospital_Distance_KM"]),
            "School distance": format_distance(record["School_Distance_KM"]),
            "Highway distance": format_distance(record["Highway_Distance_KM"]),
        }
        st.table(details, alt=f"Property details for dataset record {land_id}")
        st.caption(
            "This record is not a verified sale listing. The estimate is not an appraisal, "
            "investment return, or guarantee."
        )
