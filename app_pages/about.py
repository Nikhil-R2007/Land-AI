import pandas as pd
import streamlit as st

from config import GRANITE_MODEL_ID


def render(data: pd.DataFrame) -> None:
    st.subheader("A transparent view of the data")
    st.markdown(
        """
LandWise brings land-record filtering, historical price comparison, a machine-learning
estimate, and a contextual IBM Granite assistant into one research workspace.
"""
    )

    about_columns = st.columns(3)
    with about_columns[0]:
        with st.container(border=True, height="stretch"):
            st.markdown("**Dataset**")
            st.metric("Records", f"{len(data):,}")
            st.metric("Districts", f"{data['District'].nunique():,}")
            st.caption("The bundled dataset is synthetic and for learning only.")
    with about_columns[1]:
        with st.container(border=True, height="stretch"):
            st.markdown("**Price estimate**")
            st.caption(
                "The supplied model uses the selected record's 2022–2025 price history "
                "to estimate a price per square foot. It is not an appraisal, forecast "
                "of returns, or guarantee."
            )
    with about_columns[2]:
        with st.container(border=True, height="stretch"):
            st.markdown("**AI assistant**")
            st.caption(
                f"LandWise sends selected-record context to IBM watsonx.ai using `{GRANITE_MODEL_ID}`. "
                "Granite responses are grounded in the record and may still require independent verification."
            )

    st.warning(
        "Dataset entries are not verified land-registry records or confirmed sale listings. "
        "Ownership, legal status, and sale availability are not established by this application.",
        icon=":material/info:",
    )
    st.caption(
        "Switch between Light and Dark using the appearance toggle at the top-right of the page."
    )
