"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : dashboard_app.py
Description : Main application responsible for loading processed healthcare
              claims data, generating interactive visualizations, and
              presenting key business insights using Streamlit.

Author      : Navya Sree Ausula
Version     : 1.0.0
===============================================================================
"""

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from config import (
    CLEANED_CLAIMS_FILE,
    REPORT_TITLE,
    DEFAULT_YEAR,
)

###############################################################################
# PAGE CONFIGURATION
###############################################################################

st.set_page_config(

    page_title=REPORT_TITLE,

    layout="wide",

    initial_sidebar_state="expanded"

)

###############################################################################
# DATA LOADER
###############################################################################


@st.cache_data
def load_dataset():
    """
    Loads processed claims dataset.
    """

    dataframe = pd.read_csv(

        CLEANED_CLAIMS_FILE,

        parse_dates=["ClaimDate"]

    )

    return dataframe


###############################################################################
# SIDEBAR
###############################################################################


def sidebar_filters(dataframe):
    """
    Creates sidebar filters.
    """

    st.sidebar.title("Filters")

    years = sorted(

        dataframe["ClaimDate"]

        .dt.year

        .dropna()

        .unique()

    )

    selected_year = st.sidebar.selectbox(

        "Year",

        ["All"] + years

    )

    statuses = sorted(

        dataframe["ClaimStatus"]

        .dropna()

        .unique()

    )

    selected_status = st.sidebar.multiselect(

        "Claim Status",

        statuses,

        default=statuses

    )

    providers = sorted(

        dataframe["ProviderID"]

        .astype(str)

        .unique()

    )

    selected_provider = st.sidebar.multiselect(

        "Provider",

        providers,

        default=providers

    )

    filtered = dataframe.copy()

    if selected_year != "All":

        filtered = filtered[

            filtered["ClaimDate"].dt.year

            == selected_year

        ]

    filtered = filtered[

        filtered["ClaimStatus"]

        .isin(selected_status)

    ]

    filtered = filtered[

        filtered["ProviderID"]

        .astype(str)

        .isin(selected_provider)

    ]

    return filtered


###############################################################################
# KPI SECTION
###############################################################################


def display_kpis(dataframe):
    """
    Displays KPI cards.
    """

    total_claims = len(dataframe)

    approved = (

        dataframe["ClaimStatus"]

        == "Approved"

    ).sum()

    denied = (

        dataframe["ClaimStatus"]

        == "Denied"

    ).sum()

    total_amount = dataframe["ClaimAmount"].sum()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(

        "Total Claims",

        f"{total_claims:,}"

    )

    c2.metric(

        "Approved",

        f"{approved:,}"

    )

    c3.metric(

        "Denied",

        f"{denied:,}"

    )

    c4.metric(

        "Claim Amount",

        f"${total_amount:,.2f}"

    )


###############################################################################
# CHARTS
###############################################################################


def monthly_claim_chart(dataframe):
    """
    Monthly claims trend.
    """

    monthly = dataframe.copy()

    monthly["Month"] = (

        monthly["ClaimDate"]

        .dt.to_period("M")

        .astype(str)

    )

    chart = (

        monthly

        .groupby("Month")["ClaimAmount"]

        .sum()

        .reset_index()

    )

    figure = px.line(

        chart,

        x="Month",

        y="ClaimAmount",

        title="Monthly Claim Amount"

    )

    st.plotly_chart(

        figure,

        use_container_width=True

    )


def claim_status_chart(dataframe):
    """
    Claim status distribution.
    """

    chart = (

        dataframe

        .groupby("ClaimStatus")

        .size()

        .reset_index(name="Count")

    )

    figure = px.pie(

        chart,

        names="ClaimStatus",

        values="Count",

        hole=.45,

        title="Claim Status Distribution"

    )

    st.plotly_chart(

        figure,

        use_container_width=True

    )


def provider_chart(dataframe):
    """
    Top providers.
    """

    chart = (

        dataframe

        .groupby("ProviderID")["ClaimAmount"]

        .sum()

        .sort_values(ascending=False)

        .head(10)

        .reset_index()

    )

    figure = px.bar(

        chart,

        x="ProviderID",

        y="ClaimAmount",

        title="Top Providers by Claim Amount"

    )

    st.plotly_chart(

        figure,

        use_container_width=True

    )


def claim_amount_histogram(dataframe):
    """
    Distribution of claim amounts.
    """

    figure = px.histogram(

        dataframe,

        x="ClaimAmount",

        nbins=40,

        title="Claim Amount Distribution"

    )

    st.plotly_chart(

        figure,

        use_container_width=True

    )


###############################################################################
# DATA TABLE
###############################################################################


def display_table(dataframe):
    """
    Displays processed data.
    """

    st.subheader("Claims Dataset")

    st.dataframe(

        dataframe,

        use_container_width=True,

        hide_index=True

    )


###############################################################################
# APPLICATION
###############################################################################


def main():
    """
    Main application.
    """

    st.title(REPORT_TITLE)

    st.caption(
        "Healthcare Claims Performance Dashboard"
    )

    dataframe = load_dataset()

    dataframe = sidebar_filters(dataframe)

    display_kpis(dataframe)

    st.divider()

    left, right = st.columns(2)

    with left:

        monthly_claim_chart(dataframe)

    with right:

        claim_status_chart(dataframe)

    left, right = st.columns(2)

    with left:

        provider_chart(dataframe)

    with right:

        claim_amount_histogram(dataframe)

    st.divider()

    display_table(dataframe)


if __name__ == "__main__":

    main()