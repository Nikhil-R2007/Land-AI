import streamlit as st


THEME_PALETTES = {
    "Light": {
        "page": "#F8FAFC",
        "surface": "#FFFFFF",
        "surface_alt": "#EEF3F7",
        "text": "#172B43",
        "muted": "#5B6B7E",
        "border": "#D9E3EB",
        "sidebar": "#F1F5F9",
        "sidebar_surface": "#FFFFFF",
        "accent": "#0F766E",
        "chart_primary": "#173B5E",
        "chart_secondary": "#0F766E",
        "chat_user": "#E3F3EF",
        "chat_assistant": "#FFFFFF",
        "risk_low_bg": "#E7F5EC",
        "risk_low_text": "#176B45",
        "risk_medium_bg": "#FFF4E8",
        "risk_medium_text": "#9B4519",
        "risk_high_bg": "#FDECEC",
        "risk_high_text": "#A63838",
        "risk_unknown_bg": "#E9EFF4",
        "risk_unknown_text": "#4F6276",
        "color_scheme": "light",
    },
    "Dark": {
        "page": "#0B1220",
        "surface": "#111C2B",
        "surface_alt": "#142338",
        "text": "#E6EDF5",
        "muted": "#A9B6C5",
        "border": "#26374A",
        "sidebar": "#10243A",
        "sidebar_surface": "#17314A",
        "accent": "#0F766E",
        "chart_primary": "#7FB5D5",
        "chart_secondary": "#53C3B4",
        "chat_user": "#17314A",
        "chat_assistant": "#111C2B",
        "risk_low_bg": "#163629",
        "risk_low_text": "#9CE0B4",
        "risk_medium_bg": "#392B1A",
        "risk_medium_text": "#FFD08A",
        "risk_high_bg": "#3B2024",
        "risk_high_text": "#FFAAAA",
        "risk_unknown_bg": "#213043",
        "risk_unknown_text": "#B6C4D3",
        "color_scheme": "dark",
    },
}


def get_theme_mode() -> str:
    mode = st.session_state.get("theme_mode", "Light")
    if mode not in THEME_PALETTES:
        mode = "Light"
        st.session_state["theme_mode"] = mode
    return mode


def get_theme_palette() -> dict[str, str]:
    return THEME_PALETTES[get_theme_mode()]


def get_plotly_template() -> str:
    return "plotly_dark" if get_theme_mode() == "Dark" else "plotly_white"


def _format_theme_option(mode: str) -> str:
    icon = "light_mode" if mode == "Light" else "dark_mode"
    return f":material/{icon}: {mode} Mode"


def _theme_styles(mode: str, active_page: str) -> str:
    palette = THEME_PALETTES[mode]
    nav_key = f"landwise_nav_{active_page.casefold().replace(' ', '_')}"
    dataframe_filter = (
        """
        main [data-testid="stDataFrame"] canvas {
            filter: invert(1) hue-rotate(180deg);
        }
        """
        if mode == "Dark"
        else ""
    )
    return f"""
    <style>
    :root {{
        color-scheme: {palette["color_scheme"]};
        --lw-page: {palette["page"]};
        --lw-surface: {palette["surface"]};
        --lw-surface-alt: {palette["surface_alt"]};
        --lw-text: {palette["text"]};
        --lw-muted: {palette["muted"]};
        --lw-border: {palette["border"]};
        --lw-sidebar: {palette["sidebar"]};
        --lw-sidebar-surface: {palette["sidebar_surface"]};
        --lw-accent: {palette["accent"]};
        --lw-chat-user: {palette["chat_user"]};
        --lw-chat-assistant: {palette["chat_assistant"]};
        --lw-risk-low-bg: {palette["risk_low_bg"]};
        --lw-risk-low-text: {palette["risk_low_text"]};
        --lw-risk-medium-bg: {palette["risk_medium_bg"]};
        --lw-risk-medium-text: {palette["risk_medium_text"]};
        --lw-risk-high-bg: {palette["risk_high_bg"]};
        --lw-risk-high-text: {palette["risk_high_text"]};
        --lw-risk-unknown-bg: {palette["risk_unknown_bg"]};
        --lw-risk-unknown-text: {palette["risk_unknown_text"]};
    }}
    body, #root, #root > div, #root > div > div {{
        background-color: var(--lw-page) !important;
        color: var(--lw-text) !important;
    }}
    header[data-testid="stHeader"] {{
        background-color: var(--lw-page) !important;
        color: var(--lw-muted) !important;
        border-bottom: 1px solid var(--lw-border) !important;
    }}
    header[data-testid="stHeader"] [data-testid="stToolbar"] {{
        background-color: transparent !important;
    }}
    header[data-testid="stHeader"] * {{
        color: var(--lw-muted) !important;
        border-color: var(--lw-border) !important;
    }}
    header[data-testid="stHeader"] button {{
        background-color: transparent !important;
        color: var(--lw-text) !important;
    }}
    header[data-testid="stHeader"] button * {{
        color: var(--lw-text) !important;
    }}
    main {{
        background-color: var(--lw-page) !important;
        color: var(--lw-text) !important;
    }}
    main * {{
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main a {{
        color: var(--lw-accent) !important;
    }}
    main [data-testid="stCaptionContainer"] p,
    main small {{
        color: var(--lw-muted) !important;
    }}
    main [data-testid="stMetric"] {{
        background-color: var(--lw-surface) !important;
        border: 1px solid var(--lw-border) !important;
        border-radius: 0.8rem;
    }}
    main [data-testid="stVerticalBlock"] {{
        border-color: var(--lw-border) !important;
    }}
    main input,
    main textarea,
    main select,
    main [role="combobox"],
    main [data-testid="stChatInput"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main [data-testid="stTextInputRootElement"],
    main [data-testid="stNumberInputContainer"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main [data-testid="stSelectbox"] [role="group"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main [data-testid="stTextInputIcon"] {{
        color: var(--lw-muted) !important;
    }}
    main code {{
        background-color: var(--lw-surface-alt) !important;
        color: var(--lw-text) !important;
        border-radius: 0.25rem;
        padding: 0.1rem 0.25rem;
    }}
    main [data-testid="stAlertContainer"] {{
        background-color: var(--lw-surface-alt) !important;
        border-color: var(--lw-border) !important;
        color: var(--lw-text) !important;
    }}
    main [data-testid="stMetricDelta"] {{
        background-color: var(--lw-surface-alt) !important;
        border: 1px solid var(--lw-border) !important;
        border-radius: 999px;
        color: var(--lw-muted) !important;
    }}
    main [data-testid="stMetricDelta"] * {{
        color: var(--lw-muted) !important;
    }}
    main [data-testid="stElementToolbarButtonContainer"] {{
        background-color: var(--lw-surface-alt) !important;
        border: 1px solid var(--lw-border) !important;
        border-radius: 0.5rem;
    }}
    main [data-testid="stElementToolbarButtonContainer"] button {{
        background-color: transparent !important;
        color: var(--lw-muted) !important;
    }}
    main [data-testid="stElementToolbarButtonContainer"] button * {{
        color: var(--lw-muted) !important;
    }}
    body [data-testid="stBottom"],
    body [data-testid="stBottom"] > div {{
        background-color: var(--lw-page) !important;
        color: var(--lw-text) !important;
    }}
    body [data-testid="stChatInput"],
    body [data-testid="stChatInput"] > div,
    body [data-testid="stChatInput"] textarea {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main input::placeholder,
    main textarea::placeholder {{
        color: var(--lw-muted) !important;
        opacity: 1;
    }}
    body [role="listbox"],
    body [role="option"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
    }}
    body [data-testid="stDataFrameColumnMenu"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border: 1px solid var(--lw-border) !important;
    }}
    body [data-testid="stDataFrameColumnMenu"] *,
    body [data-testid="stDataFrameColumnMenu"] *::before,
    body [data-testid="stDataFrameColumnMenu"] *::after {{
        background-color: transparent !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    body [data-testid="stDataFrameColumnMenu"] [role="menuitem"]:hover,
    body [data-testid="stDataFrameColumnMenu"] button:hover {{
        background-color: var(--lw-surface-alt) !important;
    }}
    main button:not([kind="primary"]):not([kind="elementToolbar"]) {{
        background-color: var(--lw-surface-alt);
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main button[kind="primary"] {{
        background-color: var(--lw-accent) !important;
        color: #FFFFFF !important;
        border-color: var(--lw-accent) !important;
    }}
    main button[kind="primary"] * {{
        color: #FFFFFF !important;
    }}
    main [role="grid"],
    main [data-testid="stDataFrame"] {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
    }}
    main table th,
    main table td {{
        background-color: var(--lw-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    main [data-testid="stChatMessage"] {{
        background-color: var(--lw-chat-assistant) !important;
        border: 1px solid var(--lw-border) !important;
        border-radius: 0.8rem;
        padding: 0.75rem 1rem;
    }}
    main [data-testid="stChatMessage"][aria-label="user"] {{
        background-color: var(--lw-chat-user) !important;
    }}
    main .lw-risk-badge {{
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        border: 1px solid transparent;
        border-radius: 999px;
        font-size: 0.875rem;
        font-weight: 600;
        line-height: 1.4;
        padding: 0.25rem 0.65rem;
    }}
    main .lw-risk-badge * {{
        color: inherit !important;
    }}
    main .lw-risk-low {{
        background-color: var(--lw-risk-low-bg) !important;
        color: var(--lw-risk-low-text) !important;
    }}
    main .lw-risk-medium {{
        background-color: var(--lw-risk-medium-bg) !important;
        color: var(--lw-risk-medium-text) !important;
    }}
    main .lw-risk-high {{
        background-color: var(--lw-risk-high-bg) !important;
        color: var(--lw-risk-high-text) !important;
    }}
    main .lw-risk-unknown {{
        background-color: var(--lw-risk-unknown-bg) !important;
        color: var(--lw-risk-unknown-text) !important;
    }}
    main .lw-risk-icon {{
        font-family: "Material Symbols Rounded";
        font-size: 1.1rem;
        line-height: 1;
    }}
    .st-key-theme_mode [role="radiogroup"] {{
        background-color: var(--lw-surface) !important;
        border: 1px solid var(--lw-border) !important;
        border-radius: 0.75rem;
        padding: 0.2rem;
    }}
    .st-key-theme_mode [aria-checked="true"],
    .st-key-theme_mode [aria-pressed="true"] {{
        background-color: var(--lw-accent) !important;
        color: #FFFFFF !important;
    }}
    .st-key-theme_mode [aria-checked="true"] *,
    .st-key-theme_mode [aria-pressed="true"] * {{
        color: #FFFFFF !important;
    }}
    section[aria-label="Sidebar"] {{
        background-color: var(--lw-sidebar) !important;
        color: var(--lw-text) !important;
        border-right: 1px solid var(--lw-border) !important;
    }}
    section[aria-label="Sidebar"] * {{
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    section[aria-label="Sidebar"] [data-testid="stCaptionContainer"] p {{
        color: var(--lw-muted) !important;
    }}
    .st-key-landwise-sidebar-navigation button {{
        background-color: var(--lw-sidebar-surface) !important;
        color: var(--lw-text) !important;
        border-color: var(--lw-border) !important;
    }}
    .st-key-{nav_key} button {{
        background-color: var(--lw-accent) !important;
        color: #FFFFFF !important;
        border-color: var(--lw-accent) !important;
    }}
    .st-key-{nav_key} button * {{
        color: #FFFFFF !important;
    }}
    .st-key-landwise-sidebar-footer {{
        background-color: var(--lw-sidebar) !important;
        border-top: 1px solid var(--lw-border) !important;
    }}
    .st-key-landwise-sidebar-footer p {{
        color: var(--lw-muted) !important;
    }}
    {dataframe_filter}
    </style>
    """


def render_theme_toggle(active_page: str) -> None:
    if st.session_state.get("theme_mode") not in THEME_PALETTES:
        st.session_state["theme_mode"] = "Light"

    with st.container(horizontal=True, horizontal_alignment="right"):
        st.segmented_control(
            "Appearance",
            options=["Light", "Dark"],
            format_func=_format_theme_option,
            key="theme_mode",
            label_visibility="collapsed",
            width="content",
        )

    st.html(_theme_styles(get_theme_mode(), active_page))
