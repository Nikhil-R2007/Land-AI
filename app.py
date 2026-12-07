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
    page_title="LandWise | Land investment intelligence",
    page_icon=":material/landscape:",
    layout="wide",
    initial_sidebar_state="auto",
)

data = load_land_data()

page_options = [
    ("Dashboard", ":material/dashboard:"),
    ("Explore Lands", ":material/travel_explore:"),
    ("Price Analysis", ":material/query_stats:"),
    ("AI Assistant", ":material/robot_2:"),
    ("About", ":material/info:"),
]

page_copy = {
    "Dashboard": (
        "Smarter Land Investment Starts Here",
        "Explore data-driven land insights, compare recorded prices, and understand the selected record with clarity.",
    ),
    "Explore Lands": (
        "Explore land records",
        "Search the learning dataset by district, budget, area, property type, or record ID.",
    ),
    "Price Analysis": (
        "Understand land prices",
        "Compare recorded price history with a clearly labelled machine-learning estimate.",
    ),
    "AI Assistant": (
        "A more informed conversation",
        "Ask IBM Granite about the selected record, with its dataset context kept in view.",
    ),
    "About": (
        "Built for clearer land research",
        "Learn what the LandWise dataset and model can—and cannot—tell you.",
    ),
}

page_renderers = {
    "Dashboard": render_dashboard,
    "Explore Lands": render_explore,
    "Price Analysis": render_price_analysis,
    "AI Assistant": render_ai_assistant,
    "About": render_about,
}


def select_page(page_title: str) -> None:
    st.session_state["active_page"] = page_title


if st.session_state.get("active_page") not in page_renderers:
    st.session_state["active_page"] = "Dashboard"

with st.sidebar:
    st.image(
        str(LOGO_PATH),
        width=210,
        alt="LandWise land investment assistant",
    )
    st.caption("Investment intelligence")

    with st.container(key="landwise-sidebar-navigation"):
        for page_title, icon in page_options:
            st.button(
                page_title,
                key=f"landwise_nav_{page_title.casefold().replace(' ', '_')}",
                icon=icon,
                type=(
                    "primary"
                    if st.session_state["active_page"] == page_title
                    else "secondary"
                ),
                width="stretch",
                on_click=select_page,
                args=(page_title,),
            )

    st.space("stretch")
    with st.container(key="landwise-sidebar-footer"):
        st.caption("LANDWISE · VERSION 1.0")


def render_page(page_title: str) -> None:
    render_theme_toggle(page_title)
    hero_title, hero_description = page_copy[page_title]
    render_hero(hero_title, hero_description)

    page_renderers[page_title](data)


st.html(
    """
    <style>
    section[aria-label="Sidebar"] {
        width: 300px !important;
        min-width: 300px !important;
        max-width: 300px !important;
    }
    .st-key-landwise-sidebar-navigation button {
        border-radius: 0.65rem;
        transition: background-color 140ms ease, color 140ms ease, transform 140ms ease;
    }
    .st-key-landwise-sidebar-navigation button:hover {
        filter: brightness(1.12);
        transform: translateX(2px);
    }
    .st-key-landwise-sidebar-footer {
        position: fixed;
        left: 20px;
        bottom: 12px;
        width: 260px;
        z-index: 10;
        padding-top: 0.6rem;
    }
    .st-key-landwise-sidebar-footer p {
        font-size: 0.75rem;
    }
    @media (prefers-reduced-motion: reduce) {
        .st-key-landwise-sidebar-navigation button {
            transition: none;
        }
    }
    @media (max-width: 640px) {
        section[aria-label="Sidebar"] {
            width: 200px !important;
            min-width: 200px !important;
            max-width: 200px !important;
        }
        .st-key-landwise-sidebar-footer {
            width: 160px;
        }
    }
    </style>
    """
)

render_page(st.session_state["active_page"])
