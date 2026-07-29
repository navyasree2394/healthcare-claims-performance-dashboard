"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : utils.py
Description : Common utility functions used across the Healthcare Claims
              Performance Dashboard application.

Author      : Navya Sree Ausula
Version     : 1.0.0
===============================================================================
"""

import logging
import time
from datetime import datetime

import pandas as pd


logger = logging.getLogger(__name__)


###############################################################################
# TIMER UTILITIES
###############################################################################

def start_timer():
    """
    Starts a performance timer.
    """

    return time.perf_counter()


def stop_timer(start_time, process_name="Process"):
    """
    Stops timer and logs execution time.
    """

    elapsed = time.perf_counter() - start_time

    logger.info(
        "%s completed in %.2f seconds.",
        process_name,
        elapsed
    )

    return elapsed


###############################################################################
# DATE UTILITIES
###############################################################################

def current_timestamp():
    """
    Returns current timestamp.
    """

    return datetime.now()


def formatted_timestamp():
    """
    Returns formatted timestamp.
    """

    return datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )


###############################################################################
# DATAFRAME UTILITIES
###############################################################################

def dataframe_summary(dataframe):
    """
    Prints a simple dataframe summary.
    """

    print("=" * 70)

    print("DATAFRAME SUMMARY")

    print("=" * 70)

    print(f"Rows      : {len(dataframe)}")

    print(f"Columns   : {len(dataframe.columns)}")

    print(f"Memory MB : {round(dataframe.memory_usage(deep=True).sum() / 1024 / 1024, 2)}")

    print("=" * 70)


def missing_value_summary(dataframe):
    """
    Returns missing value summary.
    """

    summary = pd.DataFrame({

        "Missing Values": dataframe.isna().sum(),

        "Percentage": (
            dataframe.isna().mean() * 100
        ).round(2)

    })

    return summary


def duplicate_count(dataframe):
    """
    Returns duplicate row count.
    """

    return dataframe.duplicated().sum()


def remove_duplicates(dataframe):
    """
    Removes duplicate rows.
    """

    before = len(dataframe)

    dataframe = dataframe.drop_duplicates()

    after = len(dataframe)

    logger.info(

        "Removed %s duplicate rows.",

        before - after

    )

    return dataframe


###############################################################################
# EXPORT UTILITIES
###############################################################################

def export_csv(
    dataframe,
    output_file
):
    """
    Exports dataframe to CSV.
    """

    dataframe.to_csv(

        output_file,

        index=False

    )

    logger.info(

        "CSV exported: %s",

        output_file

    )


def export_excel(
    dataframe,
    output_file,
    sheet_name="Sheet1"
):
    """
    Exports dataframe to Excel.
    """

    dataframe.to_excel(

        output_file,

        sheet_name=sheet_name,

        index=False

    )

    logger.info(

        "Excel exported: %s",

        output_file

    )


###############################################################################
# VALIDATION UTILITIES
###############################################################################

def validate_required_columns(
    dataframe,
    required_columns
):
    """
    Ensures required columns exist.
    """

    missing = [

        column

        for column in required_columns

        if column not in dataframe.columns

    ]

    if missing:

        raise ValueError(

            f"Missing required columns: {missing}"

        )

    return True


def convert_numeric(
    dataframe,
    columns
):
    """
    Converts specified columns to numeric.
    """

    for column in columns:

        if column in dataframe.columns:

            dataframe[column] = pd.to_numeric(

                dataframe[column],

                errors="coerce"

            )

    return dataframe


def convert_datetime(
    dataframe,
    columns
):
    """
    Converts specified columns to datetime.
    """

    for column in columns:

        if column in dataframe.columns:

            dataframe[column] = pd.to_datetime(

                dataframe[column],

                errors="coerce"

            )

    return dataframe


###############################################################################
# KPI UTILITIES
###############################################################################

def percentage(
    numerator,
    denominator
):
    """
    Calculates percentage.
    """

    if denominator == 0:

        return 0

    return round(

        (numerator / denominator) * 100,

        2

    )


def currency(value):
    """
    Formats currency.
    """

    return f"${value:,.2f}"


###############################################################################
# CONSOLE UTILITIES
###############################################################################

def print_header(title):
    """
    Prints formatted section header.
    """

    print()

    print("=" * 80)

    print(title)

    print("=" * 80)


def print_success(message):
    """
    Prints success message.
    """

    print(f"[SUCCESS] {message}")


def print_warning(message):
    """
    Prints warning message.
    """

    print(f"[WARNING] {message}")


def print_error(message):
    """
    Prints error message.
    """

    print(f"[ERROR] {message}")


###############################################################################
# FILE UTILITIES
###############################################################################

def file_exists(path):
    """
    Checks whether a file exists.
    """

    return path.exists()


def create_directory(path):
    """
    Creates directory if it does not exist.
    """

    path.mkdir(

        parents=True,

        exist_ok=True

    )


###############################################################################
# APPLICATION INFORMATION
###############################################################################

def application_banner():
    """
    Prints application banner.
    """

    print("=" * 80)

    print("Healthcare Claims Performance Dashboard")

    print("=" * 80)

    print("Python + SQL Server + Power BI")

    print("Healthcare Analytics")

    print("=" * 80)