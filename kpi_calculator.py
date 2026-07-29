"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : kpi_calculator.py
Description : Calculates business KPIs and generates analytical summaries
              used by Power BI dashboards and executive reports.

Author      : Navya Sree Ausula
Version     : 1.0.0
===============================================================================
"""

import logging

import pandas as pd

from config import (
    KPI_OUTPUT_FILE,
    HIGH_VALUE_CLAIM,
)

logger = logging.getLogger(__name__)


class KPICalculator:
    """
    Calculates healthcare claims KPIs.
    """

    def __init__(self, dataframe):

        self.dataframe = dataframe.copy()

        self.results = {}

    ###########################################################################

    def total_claims(self):

        value = len(self.dataframe)

        self.results["Total Claims"] = value

        return value

    ###########################################################################

    def approved_claims(self):

        value = (

            self.dataframe["ClaimStatus"]

            .eq("Approved")

            .sum()

        )

        self.results["Approved Claims"] = value

        return value

    ###########################################################################

    def denied_claims(self):

        value = (

            self.dataframe["ClaimStatus"]

            .eq("Denied")

            .sum()

        )

        self.results["Denied Claims"] = value

        return value

    ###########################################################################

    def pending_claims(self):

        value = (

            self.dataframe["ClaimStatus"]

            .eq("Pending")

            .sum()

        )

        self.results["Pending Claims"] = value

        return value

    ###########################################################################

    def total_claim_amount(self):

        value = self.dataframe["ClaimAmount"].sum()

        self.results["Total Claim Amount"] = round(value, 2)

        return value

    ###########################################################################

    def average_claim_amount(self):

        value = self.dataframe["ClaimAmount"].mean()

        self.results["Average Claim Amount"] = round(value, 2)

        return value

    ###########################################################################

    def maximum_claim_amount(self):

        value = self.dataframe["ClaimAmount"].max()

        self.results["Maximum Claim Amount"] = round(value, 2)

        return value

    ###########################################################################

    def minimum_claim_amount(self):

        value = self.dataframe["ClaimAmount"].min()

        self.results["Minimum Claim Amount"] = round(value, 2)

        return value

    ###########################################################################

    def high_value_claims(self):

        value = (

            self.dataframe["ClaimAmount"]

            >= HIGH_VALUE_CLAIM

        ).sum()

        self.results["High Value Claims"] = value

        return value

    ###########################################################################

    def approval_rate(self):

        total = len(self.dataframe)

        approved = (

            self.dataframe["ClaimStatus"]

            .eq("Approved")

            .sum()

        )

        value = (

            approved / total * 100

            if total

            else 0

        )

        self.results["Approval Rate (%)"] = round(value, 2)

        return value

    ###########################################################################

    def denial_rate(self):

        total = len(self.dataframe)

        denied = (

            self.dataframe["ClaimStatus"]

            .eq("Denied")

            .sum()

        )

        value = (

            denied / total * 100

            if total

            else 0

        )

        self.results["Denial Rate (%)"] = round(value, 2)

        return value

    ###########################################################################

    def claims_by_provider(self):

        return (

            self.dataframe

            .groupby("ProviderID")["ClaimAmount"]

            .agg(

                ClaimCount="count",

                TotalClaimAmount="sum",

                AverageClaimAmount="mean"

            )

            .reset_index()

        )

    ###########################################################################

    def claims_by_status(self):

        return (

            self.dataframe

            .groupby("ClaimStatus")

            .size()

            .reset_index(name="ClaimCount")

        )

    ###########################################################################

    def monthly_claim_summary(self):

        dataframe = self.dataframe.copy()

        dataframe["Month"] = (

            dataframe["ClaimDate"]

            .dt.to_period("M")

            .astype(str)

        )

        return (

            dataframe

            .groupby("Month")["ClaimAmount"]

            .agg(

                TotalClaimAmount="sum",

                AverageClaimAmount="mean",

                TotalClaims="count"

            )

            .reset_index()

        )

    ###########################################################################

    def export_kpis(self):

        dataframe = pd.DataFrame(

            self.results.items(),

            columns=[

                "Metric",

                "Value"

            ]

        )

        dataframe.to_csv(

            KPI_OUTPUT_FILE,

            index=False

        )

        logger.info(

            "KPI summary exported."

        )

    ###########################################################################

    def generate(self):

        logger.info(

            "Generating KPI metrics."

        )

        self.total_claims()

        self.approved_claims()

        self.denied_claims()

        self.pending_claims()

        self.total_claim_amount()

        self.average_claim_amount()

        self.maximum_claim_amount()

        self.minimum_claim_amount()

        self.high_value_claims()

        self.approval_rate()

        self.denial_rate()

        self.export_kpis()

        logger.info(

            "KPI calculation completed."

        )

        return self.results