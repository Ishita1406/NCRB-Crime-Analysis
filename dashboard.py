
import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as st


st.set_page_config(
    page_title="NCRB Crime Against Women Dashboard",
    layout="wide",
)

DATA_PATH = "clean_crime_data.csv"

@st.cache_data
def load_data(path: str) -> pd.DataFrame:

    df = pd.read_csv(path)

    df["year"] = pd.to_numeric(
        df["year"],
        errors="coerce"
    )

    df["cases"] = pd.to_numeric(
        df["cases"],
        errors="coerce"
    )

    df["state"] = (
        df["state"]
        .astype(str)
        .str.strip()
    )

    df["crime_head"] = (
        df["crime_head"]
        .astype(str)
        .str.strip()
    )

    df = df[df["crime_head"].str.lower()!= "total crimes against women"].copy()

    return df


def main():

    st.title(
        "NCRB Crime Against Women — Trend Explorer"
    )

    st.caption(
        "Explore state-wise, year-wise, and category-wise "
        "crime against women trends using NCRB data."
    )

    try:

        df = load_data(DATA_PATH)

    except FileNotFoundError:

        st.error(
            f"Could not find `{DATA_PATH}`.\n\n"
            f"Make sure your cleaned CSV is in the same "
            f"directory as dashboard.py."
        )

        st.stop()

    required_columns = {
        "year",
        "state",
        "crime_head",
        "cases",
    }

    missing_columns = (
        required_columns - set(df.columns)
    )

    if missing_columns:

        st.error(
            "The cleaned CSV is missing required columns: "
            f"{missing_columns}"
        )

        st.stop()

    st.sidebar.header("Filters")

    filtered_base = df.copy()

    if filtered_base.empty:
        st.error("No valid data available after applying the data-level filter.")
        st.stop()

    year_min = int(
        filtered_base["year"].min()
    )

    year_max = int(
        filtered_base["year"].max()
    )

    year_range = st.sidebar.slider(
        "Year range",
        min_value=year_min,
        max_value=year_max,
        value=(year_min, year_max),
    )

    all_states = sorted(
        filtered_base["state"]
        .dropna()
        .unique()
    )

    selected_states = st.sidebar.multiselect(
        "States / UTs",
        all_states,
        default=[],
        help="Leave empty to include all states and UTs.",
    )

    all_crimes = sorted(
        filtered_base["crime_head"]
        .dropna()
        .unique()
    )

    selected_crimes = st.sidebar.multiselect(
        "Crime categories",
        all_crimes,
        default=[],
        help="Leave empty to include all crime categories.",
    )

    has_rate = (
        "crime_rate_per_100k" in filtered_base.columns
        and filtered_base["crime_rate_per_100k"]
        .notna()
        .any()
    )

    metric = "cases"
    metric_label = "Total cases"

    if has_rate:

        metric_choice = st.sidebar.radio(
            "Metric",
            [
                "Total cases",
                "Crime rate per 100,000 population",
            ],
        )

        if metric_choice.startswith("Crime rate"):

            metric = "crime_rate_per_100k"

            metric_label = (
                "Crime rate per 100,000 population"
            )

    filtered = filtered_base[
        (filtered_base["year"] >= year_range[0])
        &
        (filtered_base["year"] <= year_range[1])
    ].copy()

    if selected_states:

        filtered = filtered[
            filtered["state"].isin(selected_states)
        ]

    if selected_crimes:

        filtered = filtered[
            filtered["crime_head"].isin(selected_crimes)
        ]


    if filtered.empty:

        st.warning(
            "No data available for the selected filters. "
            "Try widening your selection."
        )

        st.stop()

    latest_year = int(
        filtered["year"].max()
    )

    previous_year = latest_year - 1

    latest_data = filtered[
        filtered["year"] == latest_year
    ]

    previous_data = filtered[
        filtered["year"] == previous_year
    ]

    total_latest = latest_data["cases"].sum()

    total_previous = previous_data["cases"].sum()

    if total_previous > 0:

        pct_change = (
            (total_latest - total_previous)
            / total_previous
            * 100
        )

    else:

        pct_change = np.nan

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        f"Total cases ({latest_year})",
        f"{total_latest:,.0f}",
    )

    col2.metric(
        f"YoY change ({previous_year} → {latest_year})",
        (
            f"{pct_change:+.1f}%"
            if not np.isnan(pct_change)
            else "N/A"
        ),
    )

    col3.metric(
        "States / UTs",
        filtered["state"].nunique(),
    )

    col4.metric(
        "Crime categories",
        filtered["crime_head"].nunique(),
    )

    st.divider()


    st.subheader("Crime trend over time")

    trend = (
        filtered
        .groupby(
            ["year", "crime_head"],
            as_index=False
        )[metric]
        .sum()
    )

    fig_trend = px.line(
        trend,
        x="year",
        y=metric,
        color="crime_head",
        markers=True,
        labels={
            metric: metric_label,
            "year": "Year",
            "crime_head": "Crime category",
        },
        title="Crime trends across selected years",
    )

    fig_trend.update_layout(
        hovermode="x unified",
        legend_title_text="Crime category",
    )

    st.plotly_chart(
        fig_trend,
        use_container_width=True,
    )

    st.subheader(
        f"Top states / UTs by {metric_label.lower()} "
        f"({latest_year})"
    )

    state_latest = (
        latest_data
        .groupby(
            "state",
            as_index=False
        )[metric]
        .sum()
        .sort_values(
            metric,
            ascending=False
        )
        .head(15)
    )

    fig_bar = px.bar(
        state_latest,
        x=metric,
        y="state",
        orientation="h",
        labels={
            metric: metric_label,
            "state": "State / UT",
        },
        title=(
            f"Top 15 states / UTs — {latest_year}"
        ),
        text=metric,
    )

    fig_bar.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        }
    )

    fig_bar.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
    )

    st.plotly_chart(
        fig_bar,
        use_container_width=True,
    )

    st.subheader(
        f"Crime category breakdown ({latest_year})"
    )

    cat_latest = (
        latest_data
        .groupby(
            "crime_head",
            as_index=False
        )[metric]
        .sum()
        .sort_values(
            metric,
            ascending=False
        )
    )

    fig_pie = px.pie(
        cat_latest,
        names="crime_head",
        values=metric,
        hole=0.45,
        title=(
            f"Crime categories — {latest_year}"
        ),
    )

    fig_pie.update_traces(
        textposition="inside",
        textinfo="percent",
    )

    st.plotly_chart(
        fig_pie,
        use_container_width=True,
    )

    st.subheader(
        "State-wise trend"
    )

    if selected_states:

        state_trend = (
            filtered
            .groupby(
                ["year", "state"],
                as_index=False
            )[metric]
            .sum()
        )

        fig_state_trend = px.line(
            state_trend,
            x="year",
            y=metric,
            color="state",
            markers=True,
            labels={
                metric: metric_label,
                "year": "Year",
                "state": "State / UT",
            },
            title="Selected states over time",
        )

        fig_state_trend.update_layout(
            hovermode="x unified"
        )

        st.plotly_chart(
            fig_state_trend,
            use_container_width=True,
        )

    else:

        st.info(
            "Select one or more states from the sidebar "
            "to see their individual trends."
        )

    st.subheader(
        f"Top crime categories ({latest_year})"
    )

    top_categories = (
        latest_data
        .groupby(
            "crime_head",
            as_index=False
        )["cases"]
        .sum()
        .sort_values(
            "cases",
            ascending=False
        )
        .head(10)
    )

    fig_categories = px.bar(
        top_categories,
        x="cases",
        y="crime_head",
        orientation="h",
        labels={
            "cases": "Cases",
            "crime_head": "Crime category",
        },
        title=(
            f"Top 10 crime categories — {latest_year}"
        ),
        text="cases",
    )

    fig_categories.update_layout(
        yaxis={
            "categoryorder": "total ascending"
        }
    )

    fig_categories.update_traces(
        texttemplate="%{text:,.0f}",
        textposition="outside",
    )

    st.plotly_chart(
        fig_categories,
        use_container_width=True,
    )

    with st.expander("View filtered data"):

        st.dataframe(
            filtered.sort_values(
                ["year", "state", "crime_head"]
            ),
            use_container_width=True,
        )

        csv_data = filtered.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download filtered data as CSV",
            csv_data,
            "filtered_crime_data.csv",
            "text/csv",
        )

    st.divider()

    st.caption(
        f"Dataset covers {year_min}–{year_max}. "
        "Source: National Crime Records Bureau (NCRB), "
        "Crime in India."
    )

    st.caption(
        "Crime figures represent reported/recorded cases "
        "and should not be interpreted as a direct measure "
        "of the true incidence of crime."
    )

if __name__ == "__main__":
    main()