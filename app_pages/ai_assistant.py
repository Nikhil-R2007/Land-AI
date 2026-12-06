import pandas as pd
import streamlit as st

from config import GRANITE_MODEL_ID
from services.granite_service import generate_granite_response
from ui.components import get_selected_land_context, render_risk_badge
from utils.helpers import format_currency, format_land_size


def render(data: pd.DataFrame) -> None:
    selected_land, prediction = get_selected_land_context(data)

    st.subheader("IBM Granite assistant")
    st.caption(
        f"Model: `{GRANITE_MODEL_ID}` · Responses use the selected dataset record and do not confirm sale availability."
    )

    if selected_land is None:
        st.info("Select a matching land record in the filters above to start a conversation.")
        return

    land_id = str(selected_land["Land_ID"])
    with st.container(border=True):
        st.markdown(f"**Current context · {land_id}**")
        context_columns = st.columns(4)
        context_columns[0].caption(
            f"District  \n{selected_land['District']} · {selected_land['Area']}"
        )
        context_columns[1].caption(
            f"Land size  \n{format_land_size(selected_land['Land_Size_Sqft'])}"
        )
        context_columns[2].caption(
            "Recorded 2026 price  \n"
            f"{format_currency(selected_land['Price_Per_Sqft_2026'], 2)} / sqft"
        )
        context_columns[3].caption(
            "ML estimate  \n"
            f"{format_currency(prediction, 2)} / sqft"
            if prediction is not None
            else "ML estimate unavailable"
        )
        render_risk_badge(selected_land["Risk_Category"])

    chat_histories = st.session_state.setdefault("chat_history_by_land", {})
    chat_history = chat_histories.setdefault(land_id, [])
    for message in chat_history:
        with st.chat_message(
            message["role"],
            avatar=":material/person:" if message["role"] == "user" else ":material/robot_2:",
        ):
            st.markdown(message["content"])

    question = st.chat_input(
        f"Ask Granite about {land_id}, pricing, property details, or risk",
        key="land_chat_input",
        submit_mode="disable",
    )

    if question:
        previous_messages = chat_history[-6:]
        chat_history.append({"role": "user", "content": question})
        with st.chat_message("user", avatar=":material/person:"):
            st.markdown(question)

        conversation = "\n".join(
            f"{message['role'].capitalize()}: {message['content']}"
            for message in previous_messages
        )
        land_context = f"""
Selected land details:
- Land ID: {land_id}
- District: {selected_land['District']}
- Area: {selected_land['Area']}
- Land type: {selected_land['Land_Type']}
- Land-use zoning: {selected_land['Land_Use_Zoning']}
- Land size: {format_land_size(selected_land['Land_Size_Sqft'])}
- Recorded 2026 price: {format_currency(selected_land['Price_Per_Sqft_2026'], 2)} per sqft
- Recorded 2026 total value: {format_currency(selected_land['Total_Land_Value_2026'])}
- Model-predicted price per sqft: {format_currency(prediction, 2) if prediction is not None else "unavailable"}
- Investment risk in the dataset: {selected_land['Risk_Category']}
- Road access: {selected_land['Road_Access']}
- Water availability: {selected_land['Water_Availability']}
- Electricity availability: {selected_land['Electricity_Availability']}
- Approval status: {selected_land['Land_Approval_Status']}
- Flood risk: {selected_land['Flood_Risk']}
- Sale availability: not recorded; it is not confirmed.
"""
        prompt = f"""
Answer using only the selected land details below. Be concise and do not invent facts,
availability, prices, investment returns, or guarantees. Treat the model output as an
estimate, not a confirmed price. If information is missing, say it is not available in
the record. If asked whether the land is for sale, clearly state that sale availability
is not confirmed.

{land_context}
"""
        if conversation:
            prompt += f"\nRecent conversation:\n{conversation}\n"
        prompt += f"\nUser question: {question}"

        with st.chat_message("assistant", avatar=":material/robot_2:"):
            with st.spinner("IBM Granite is responding..."):
                try:
                    answer = generate_granite_response(prompt)
                except (RuntimeError, ValueError) as error:
                    st.error(f"IBM Granite could not respond: {error}")
                else:
                    st.markdown(answer)
                    chat_history.append({"role": "assistant", "content": answer})
