import streamlit as st

from app_pages.about import render as render_about
from app_pages.ai_assistant import render as render_ai_assistant
from app_pages.dashboard import render as render_dashboard
from app_pages.explore import render as render_explore
from app_pages.price_analysis import render as render_price_analysis
from config import LOGO_PATH
from ui.components import render_hero
from ui.theme import render_theme_toggle
from utils.data_loader import load_land_data


st.set_page_config(
    page_title="LandWise",
    page_icon="🌍",
    layout="wide"
)

st.title("LandWise")
st.subheader("AI-Powered Land Investment and Recommendation System")

st.write(
    "Find suitable land based on your budget, "
    "location, area and investment requirements."
)

st.info("Welcome to LandWise! Your land recommendation journey starts here.")

st.sidebar.title("LandWise Navigation")

page = st.sidebar.selectbox(
    "Choose a page",
    ["Home", "Find Land", "Recommendations", "About"]
)

if page == "Home":
    st.header("Welcome")
    st.write("Explore suitable land investment opportunities.")

elif page == "Find Land":
    st.header("Find Your Land")
    st.write("Land search functionality will be added soon.")

elif page == "Recommendations":
    st.header("Land Recommendations")
    st.write("ML-powered recommendations will be added soon.")

elif page == "About":
    st.header("About LandWise")
    st.write(
        "LandWise helps users explore and evaluate "
        "land investment opportunities."
    )
