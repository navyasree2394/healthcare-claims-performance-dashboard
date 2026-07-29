"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : claims_data_loader.py
Description : Extracts healthcare claims data from Microsoft SQL Server,
              validates connectivity, executes SQL queries, performs
              preliminary profiling, and exports datasets for downstream
              processing.

Author      : Navya Sree Ausula
Version     : 1.0.0
===============================================================================
"""

import logging
import time
from pathlib import Path

import pandas as pd
import pyodbc

from config import (
    DATABASE,
    CLAIMS_FILE,
    PATIENTS_FILE,
    PROVIDERS_FILE,
    PAYMENTS_FILE,
    TABLE_CLAIMS,
    TABLE_PATIENTS,
    TABLE_PROVIDERS,
    TABLE_PAYMENTS,
    LOG_DIRECTORY,
    DEFAULT_BATCH_SIZE,
    DEFAULT_TIMESTAMP_FORMAT,
)

###############################################################################
# LOGGING CONFIGURATION
###############################################################################

LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIRECTORY / "claims_loader.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)

logger = logging.getLogger(__name__)

###############################################################################
# DATABASE CONNECTION
###############################################################################


class SQLServerConnection:
    """
    Creates and manages SQL Server connections.
    """

    def __init__(self):

        self.connection = None

    def connect(self):
        """
        Establishes SQL Server connection.
        """

        try:

            logger.info("Connecting to SQL Server...")

            self.connection = pyodbc.connect(

                f"DRIVER={{{DATABASE['driver']}}};"
                f"SERVER={DATABASE['server']},{DATABASE['port']};"
                f"DATABASE={DATABASE['database']};"
                f"UID={DATABASE['username']};"
                f"PWD={DATABASE['password']};"
                f"TrustServerCertificate=yes;"

            )

            logger.info("Connection established successfully.")

            return self.connection

        except Exception as error:

            logger.exception(error)

            raise

    def disconnect(self):
        """
        Closes SQL Server connection.
        """

        if self.connection:

            self.connection.close()

            logger.info("Database connection closed.")

###############################################################################
# DATA LOADER
###############################################################################


class ClaimsDataLoader:
    """
    Responsible for extracting healthcare datasets.
    """

    def __init__(self):

        self.database = SQLServerConnection()

        self.connection = None

    ###########################################################################

    def open_connection(self):

        self.connection = self.database.connect()

    ###########################################################################

    def close_connection(self):

        self.database.disconnect()

    ###########################################################################

    def execute_query(self, query):
        """
        Executes SQL query and returns DataFrame.
        """

        logger.info("Executing SQL query.")

        dataframe = pd.read_sql(query, self.connection)

        logger.info(
            "Retrieved %s rows.",
            len(dataframe)
        )

        return dataframe

    ###########################################################################

    def preview_dataset(self, dataframe, name):
        """
        Prints dataset preview.
        """

        print("\n" + "=" * 70)

        print(name)

        print("=" * 70)

        print(dataframe.head())

        print()

    ###########################################################################

    def dataset_information(self, dataframe):
        """
        Displays DataFrame information.
        """

        print()

        print(dataframe.info())

        print()

    ###########################################################################

    def dataset_statistics(self, dataframe):
        """
        Displays statistical summary.
        """

        print(dataframe.describe(include="all"))

    ###########################################################################

    def null_analysis(self, dataframe):
        """
        Displays null count.
        """

        print()

        print("Null Value Summary")

        print("-" * 40)

        print(dataframe.isnull().sum())

        print()

    ###########################################################################

    def duplicate_analysis(self, dataframe):
        """
        Displays duplicate count.
        """

        duplicates = dataframe.duplicated().sum()

        print()

        print(f"Duplicate Rows : {duplicates}")

        print()

    ###########################################################################

    def load_claims(self):
        """
        Loads healthcare claims.
        """

        logger.info("Loading claims dataset.")

        query = f"""
        SELECT *
        FROM {TABLE_CLAIMS}
        """

        dataframe = self.execute_query(query)

        dataframe.to_csv(

            CLAIMS_FILE,

            index=False

        )

        logger.info(

            "Claims dataset exported."

        )

        return dataframe

    ###########################################################################

    def load_patients(self):
        """
        Loads patients.
        """

        query = f"""
        SELECT *
        FROM {TABLE_PATIENTS}
        """

        dataframe = self.execute_query(query)

        dataframe.to_csv(

            PATIENTS_FILE,

            index=False

        )

        return dataframe

    ###########################################################################

    def load_providers(self):
        """
        Loads providers.
        """

        query = f"""
        SELECT *
        FROM {TABLE_PROVIDERS}
        """

        dataframe = self.execute_query(query)

        dataframe.to_csv(

            PROVIDERS_FILE,

            index=False

        )

        return dataframe

    ###########################################################################

    def load_payments(self):
        """
        Loads payments.
        """

        query = f"""
        SELECT *
        FROM {TABLE_PAYMENTS}
        """

        dataframe = self.execute_query(query)

        dataframe.to_csv(

            PAYMENTS_FILE,

            index=False

        )

        return dataframe

    ###########################################################################

    def profile_dataset(self, dataframe, dataset_name):
        """
        Generates a high-level profile of the dataset.
        """

        print("\n" + "=" * 80)
        print(f"Dataset Profile : {dataset_name}")
        print("=" * 80)

        print(f"Rows              : {len(dataframe)}")
        print(f"Columns           : {len(dataframe.columns)}")
        print(f"Memory Usage (MB) : {round(dataframe.memory_usage(deep=True).sum() / (1024 * 1024), 2)}")

        print("\nColumn Names")
        print("-" * 80)

        for column in dataframe.columns:
            print(column)

        print("\nData Types")
        print("-" * 80)

        print(dataframe.dtypes)

        print("\n")

    ###########################################################################

    def value_distribution(
        self,
        dataframe,
        column_name,
        top=10
    ):
        """
        Displays the most common values in a column.
        """

        if column_name not in dataframe.columns:

            logger.warning(
                "%s not found.",
                column_name
            )

            return

        print("\n")

        print("=" * 70)

        print(f"Top {top} Values : {column_name}")

        print("=" * 70)

        print(

            dataframe[column_name]
            .value_counts(dropna=False)
            .head(top)

        )

        print()

    ###########################################################################

    def convert_date_columns(
        self,
        dataframe,
        columns
    ):
        """
        Converts columns to datetime.
        """

        for column in columns:

            if column in dataframe.columns:

                dataframe[column] = pd.to_datetime(

                    dataframe[column],

                    errors="coerce"

                )

        return dataframe

    ###########################################################################

    def convert_numeric_columns(
        self,
        dataframe,
        columns
    ):
        """
        Converts numeric columns.
        """

        for column in columns:

            if column in dataframe.columns:

                dataframe[column] = pd.to_numeric(

                    dataframe[column],

                    errors="coerce"

                )

        return dataframe

    ###########################################################################

    def remove_duplicate_records(
        self,
        dataframe
    ):
        """
        Removes duplicate records.
        """

        before = len(dataframe)

        dataframe = dataframe.drop_duplicates()

        after = len(dataframe)

        logger.info(

            "Removed %s duplicate rows.",

            before - after

        )

        return dataframe

    ###########################################################################

    def remove_empty_rows(
        self,
        dataframe
    ):
        """
        Removes fully empty rows.
        """

        before = len(dataframe)

        dataframe = dataframe.dropna(how="all")

        after = len(dataframe)

        logger.info(

            "Removed %s empty rows.",

            before - after

        )

        return dataframe

    ###########################################################################

    def missing_value_percentage(
        self,
        dataframe
    ):
        """
        Calculates missing value percentages.
        """

        result = (

            dataframe.isna()

            .sum()

            / len(dataframe)

            * 100

        ).round(2)

        print()

        print("=" * 70)

        print("Missing Value Percentage")

        print("=" * 70)

        print(result)

        print()

    ###########################################################################

    def execute_custom_query(
        self,
        query
    ):
        """
        Executes any SQL query.
        """

        start = time.perf_counter()

        dataframe = pd.read_sql(

            query,

            self.connection

        )

        elapsed = time.perf_counter() - start

        logger.info(

            "Query executed in %.2f seconds.",

            elapsed

        )

        return dataframe

    ###########################################################################

    def export_dataframe(
        self,
        dataframe,
        output_path
    ):
        """
        Exports DataFrame as CSV.
        """

        dataframe.to_csv(

            output_path,

            index=False

        )

        logger.info(

            "Exported %s",

            output_path

        )

    ###########################################################################

    def print_summary(
        self,
        dataframe,
        dataset_name
    ):
        """
        Prints dataset summary.
        """

        print("\n")

        print("=" * 80)

        print(dataset_name)

        print("=" * 80)

        print(f"Rows    : {len(dataframe)}")
        print(f"Columns : {len(dataframe.columns)}")

        duplicates = dataframe.duplicated().sum()

        print(f"Duplicates : {duplicates}")

        nulls = dataframe.isnull().sum().sum()

        print(f"Null Values : {nulls}")

        print("=" * 80)

        print()