"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : data_preprocessing.py
Description : Cleans, validates, standardizes, and prepares healthcare claims
              data before KPI generation and dashboard reporting.

Author      : Navya Sree Ausula
Version     : 1.0.0
===============================================================================
"""

import logging

import pandas as pd

from config import (
    CLEANED_CLAIMS_FILE,
    VALIDATED_CLAIMS_FILE,
    DATE_COLUMNS,
    NUMERIC_COLUMNS,
    MANDATORY_COLUMNS,
)

###############################################################################
# LOGGER
###############################################################################

logger = logging.getLogger(__name__)

###############################################################################
# DATA PREPROCESSOR
###############################################################################


class DataPreprocessor:
    """
    Performs preprocessing operations on healthcare claims data.
    """

    def __init__(self, dataframe):

        self.dataframe = dataframe.copy()

    ###########################################################################

    def standardize_column_names(self):
        """
        Removes leading/trailing spaces and converts column names
        into a standardized format.
        """

        self.dataframe.columns = [

            column.strip()

            .replace(" ", "_")

            .replace("-", "_")

            for column in self.dataframe.columns

        ]

        logger.info("Column names standardized.")

    ###########################################################################

    def remove_duplicate_claims(self):
        """
        Removes duplicate records.
        """

        before = len(self.dataframe)

        self.dataframe.drop_duplicates(

            inplace=True

        )

        after = len(self.dataframe)

        logger.info(

            "Removed %s duplicate records.",

            before - after

        )

    ###########################################################################

    def remove_empty_rows(self):
        """
        Removes completely empty rows.
        """

        before = len(self.dataframe)

        self.dataframe.dropna(

            how="all",

            inplace=True

        )

        after = len(self.dataframe)

        logger.info(

            "Removed %s empty rows.",

            before - after

        )

    ###########################################################################

    def validate_required_columns(self):
        """
        Ensures all mandatory columns exist.
        """

        missing_columns = [

            column

            for column in MANDATORY_COLUMNS

            if column not in self.dataframe.columns

        ]

        if missing_columns:

            raise ValueError(

                f"Missing required columns: {missing_columns}"

            )

        logger.info(

            "Mandatory columns validated."

        )

    ###########################################################################

    def convert_date_columns(self):
        """
        Converts date columns.
        """

        for column in DATE_COLUMNS:

            if column in self.dataframe.columns:

                self.dataframe[column] = pd.to_datetime(

                    self.dataframe[column],

                    errors="coerce"

                )

        logger.info(

            "Date conversion completed."

        )

    ###########################################################################

    def convert_numeric_columns(self):
        """
        Converts numeric columns.
        """

        for column in NUMERIC_COLUMNS:

            if column in self.dataframe.columns:

                self.dataframe[column] = pd.to_numeric(

                    self.dataframe[column],

                    errors="coerce"

                )

        logger.info(

            "Numeric conversion completed."

        )

    ###########################################################################

    def remove_negative_claim_amounts(self):
        """
        Removes claims with negative amounts.
        """

        if "ClaimAmount" not in self.dataframe.columns:

            return

        before = len(self.dataframe)

        self.dataframe = self.dataframe[

            self.dataframe["ClaimAmount"] >= 0

        ]

        after = len(self.dataframe)

        logger.info(

            "Removed %s negative claim amounts.",

            before - after

        )

    ###########################################################################

    def fill_missing_values(self):
        """
        Replaces missing values where applicable.
        """

        object_columns = self.dataframe.select_dtypes(

            include="object"

        ).columns

        for column in object_columns:

            self.dataframe[column] = (

                self.dataframe[column]

                .fillna("Unknown")

            )

        numeric_columns = self.dataframe.select_dtypes(

            include="number"

        ).columns

        for column in numeric_columns:

            self.dataframe[column] = (

                self.dataframe[column]

                .fillna(0)

            )

        logger.info(

            "Missing values handled."

        )

    ###########################################################################

    def save(self):
        """
        Saves processed datasets.
        """

        self.dataframe.to_csv(

            CLEANED_CLAIMS_FILE,

            index=False

        )

        self.dataframe.to_csv(

            VALIDATED_CLAIMS_FILE,

            index=False

        )

        logger.info(

            "Processed datasets saved."

        )

    ###########################################################################

    def preprocess(self):
        """
        Executes the preprocessing pipeline.
        """

        logger.info(

            "Starting preprocessing pipeline."

        )

        self.standardize_column_names()

        self.validate_required_columns()

        self.remove_duplicate_claims()

        self.remove_empty_rows()

        self.convert_date_columns()

        self.convert_numeric_columns()

        self.remove_negative_claim_amounts()

        self.fill_missing_values()

        self.save()

        logger.info(

            "Preprocessing completed."

        )

        return self.dataframe

