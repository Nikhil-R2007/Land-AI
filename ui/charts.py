import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from ui.theme import get_plotly_template, get_theme_palette


PRICE_COLUMNS = [
    "Price_Per_Sqft_2022",
    "Price_Per_Sqft_2023",
    "Price_Per_Sqft_2024",
    "Price_Per_Sqft_2025",
    "Price_Per_Sqft_2026",
]
YEARS = ["2022", "2023", "2024", "2025", "2026"]


def _style_figure(figure: go.Figure, *, margin: dict[str, int]) -> None:
    palette = get_theme_palette()
    figure.update_layout(
        template=get_plotly_template(),
        paper_bgcolor=palette["surface"],
        plot_bgcolor=palette["surface"],
        font={"family": "sans-serif", "color": palette["text"], "size": 12},
        hoverlabel={
            "bgcolor": palette["surface_alt"],
            "font": {"color": palette["text"]},
        },
        margin=margin,
    )
    figure.update_xaxes(
        showgrid=False,
        linecolor=palette["border"],
        tickfont={"color": palette["muted"]},
        title_font={"color": palette["text"]},
    )
    figure.update_yaxes(
        gridcolor=palette["border"],
        linecolor=palette["border"],
        tickfont={"color": palette["muted"]},
        title_font={"color": palette["text"]},
        zerolinecolor=palette["border"],
    )


def render_selected_price_history(
    record: pd.Series, prediction: float | None, *, key: str
) -> None:
    palette = get_theme_palette()
    figure = go.Figure()
    figure.add_trace(
        go.Scatter(
            x=YEARS,
            y=[record[column] for column in PRICE_COLUMNS],
            mode="lines+markers",
            name="Recorded price",
            line={"color": palette["chart_primary"], "width": 3},
            marker={"size": 8},
            hovertemplate="%{x}<br>₹%{y:,.2f} per sqft<extra></extra>",
        )
    )
    figure.add_trace(
        go.Scatter(
            x=YEARS,
            y=[None, None, None, None, prediction],
            mode="lines+markers",
            name="ML estimate",
            line={"color": palette["chart_secondary"], "dash": "dash", "width": 2},
            marker={"size": 10, "symbol": "diamond"},
            hovertemplate="%{x}<br>₹%{y:,.2f} per sqft<extra></extra>",
        )
    )
    figure.update_layout(
        xaxis_title="Year",
        yaxis_title="Price per sqft (₹)",
        hovermode="x unified",
        legend={"orientation": "h", "yanchor": "bottom", "y": 1.02, "x": 0},
    )
    figure.update_yaxes(tickprefix="₹", tickformat=",.0f")
    _style_figure(figure, margin={"l": 72, "r": 20, "t": 48, "b": 52})

    with st.container(border=True):
        st.subheader("Recorded price history and model estimate")
        st.caption(
            "Recorded dataset prices are shown as a solid line; the model's 2026 estimate is separate."
        )
        st.plotly_chart(
            figure,
            width="stretch",
            height=330,
            key=key,
            theme=None,
            alt=f"Recorded price history for land {record['Land_ID']} from 2022 to 2026, with a separate 2026 model estimate",
        )


def render_market_price_trend(data: pd.DataFrame) -> None:
    palette = get_theme_palette()
    figure = go.Figure(
        go.Scatter(
            x=YEARS,
            y=[data[column].mean() for column in PRICE_COLUMNS],
            mode="lines+markers",
            name="Average recorded price",
            line={"color": palette["chart_primary"], "width": 3},
            marker={"size": 8},
            fill="tozeroy",
            fillcolor=(
                "rgba(23, 59, 94, 0.10)"
                if get_plotly_template() == "plotly_white"
                else "rgba(127, 181, 213, 0.16)"
            ),
            hovertemplate="%{x}<br>₹%{y:,.2f} per sqft<extra></extra>",
        )
    )
    figure.update_layout(
        xaxis_title="Year",
        yaxis_title="Average price per sqft (₹)",
        showlegend=False,
    )
    figure.update_yaxes(tickprefix="₹", tickformat=",.0f")
    _style_figure(figure, margin={"l": 72, "r": 18, "t": 22, "b": 52})

    with st.container(border=True):
        st.subheader("Average recorded price trend")
        st.caption("Mean price per sqft across all records in the dataset.")
        st.plotly_chart(
            figure,
            width="stretch",
            height=320,
            theme=None,
            alt="Average recorded price per square foot across the dataset from 2022 to 2026",
        )


def render_district_price_chart(data: pd.DataFrame) -> None:
    palette = get_theme_palette()
    district_prices = (
        data.groupby("District", as_index=False)["Price_Per_Sqft_2026"]
        .mean()
        .rename(
            columns={
                "District": "District",
                "Price_Per_Sqft_2026": "Average price",
            }
        )
        .sort_values("Average price", ascending=False)
        .head(8)
        .sort_values("Average price", ascending=True)
    )
    figure = go.Figure(
        go.Bar(
            x=district_prices["Average price"],
            y=district_prices["District"],
            orientation="h",
            marker_color=palette["chart_secondary"],
            hovertemplate="%{y}<br>₹%{x:,.2f} per sqft<extra></extra>",
        )
    )
    figure.update_layout(
        xaxis_title="Average price per sqft (₹)",
        showlegend=False,
    )
    figure.update_xaxes(tickprefix="₹", tickformat=",.0f")
    _style_figure(figure, margin={"l": 112, "r": 24, "t": 18, "b": 52})

    with st.container(border=True):
        st.subheader("Districts with the highest recorded averages")
        st.caption("Top eight district averages for 2026 in this dataset.")
        st.plotly_chart(
            figure,
            width="stretch",
            height=320,
            theme=None,
            alt="Eight districts with the highest 2026 average recorded price per square foot",
        )
