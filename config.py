"""
===============================================================================
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------

File        : config.py
Description : Centralized configuration module used across the Healthcare
              Claims Performance Dashboard application.

This module contains configuration values for:

    • Project metadata
    • Directory structure
    • Database connectivity
    • Input and output files
    • Dashboard configuration
    • Healthcare business rules
    • KPI thresholds
    • Data validation rules
    • Logging
    • Reporting
    • Export configuration
    • Performance tuning

Keeping all configurable values in one place makes the application easier to
maintain and prevents hard-coded values throughout the project.

Author  : Navya Sree Ausula
Version : 1.0.0
Python  : 3.11+
===============================================================================
"""

from pathlib import Path
from datetime import datetime
import os

###############################################################################
# PROJECT INFORMATION
###############################################################################

PROJECT_NAME = "Healthcare Claims Performance Dashboard"

PROJECT_CODE = "HCPD"

PROJECT_VERSION = "1.0.0"

PROJECT_AUTHOR = "Navya Sree Ausula"

PROJECT_OWNER = "Healthcare Analytics Team"

PROJECT_DESCRIPTION = (
    "End-to-end healthcare claims analytics solution built using "
    "Python, SQL Server, and Power BI."
)

APPLICATION_NAME = PROJECT_NAME

APPLICATION_VERSION = PROJECT_VERSION

APPLICATION_LANGUAGE = "Python"

SUPPORTED_DATABASE = "Microsoft SQL Server"

SUPPORTED_REPORTING_TOOL = "Power BI"

CURRENT_YEAR = datetime.now().year

BUILD_TIMESTAMP = datetime.now()

###############################################################################
# ENVIRONMENT
###############################################################################

APPLICATION_ENVIRONMENT = os.getenv(
    "APPLICATION_ENVIRONMENT",
    "Development"
)

DEBUG_MODE = True

TEST_MODE = False

ENABLE_CACHE = False

ENABLE_CONSOLE_LOGGING = True

ENABLE_FILE_LOGGING = True

ENABLE_SQL_LOGGING = False

ENABLE_DATA_VALIDATION = True

ENABLE_KPI_CALCULATIONS = True

ENABLE_DATA_PROFILING = True

ENABLE_REPORT_EXPORT = True

ENABLE_DATA_ARCHIVING = True

###############################################################################
# DIRECTORY CONFIGURATION
###############################################################################

BASE_DIRECTORY = Path(__file__).resolve().parent

DATA_DIRECTORY = BASE_DIRECTORY / "data"

INPUT_DIRECTORY = DATA_DIRECTORY / "input"

OUTPUT_DIRECTORY = DATA_DIRECTORY / "output"

ARCHIVE_DIRECTORY = DATA_DIRECTORY / "archive"

TEMP_DIRECTORY = DATA_DIRECTORY / "temp"

LOG_DIRECTORY = BASE_DIRECTORY / "logs"

REPORT_DIRECTORY = BASE_DIRECTORY / "reports"

EXPORT_DIRECTORY = BASE_DIRECTORY / "exports"

SQL_DIRECTORY = BASE_DIRECTORY / "sql"

DOCUMENTATION_DIRECTORY = BASE_DIRECTORY / "documentation"

NOTEBOOK_DIRECTORY = BASE_DIRECTORY / "notebooks"

CACHE_DIRECTORY = BASE_DIRECTORY / "cache"

BACKUP_DIRECTORY = BASE_DIRECTORY / "backup"

CONFIGURATION_DIRECTORY = BASE_DIRECTORY / "configuration"

PROJECT_DIRECTORIES = [

    DATA_DIRECTORY,

    INPUT_DIRECTORY,

    OUTPUT_DIRECTORY,

    ARCHIVE_DIRECTORY,

    TEMP_DIRECTORY,

    LOG_DIRECTORY,

    REPORT_DIRECTORY,

    EXPORT_DIRECTORY,

    SQL_DIRECTORY,

    DOCUMENTATION_DIRECTORY,

    NOTEBOOK_DIRECTORY,

    CACHE_DIRECTORY,

    BACKUP_DIRECTORY,

    CONFIGURATION_DIRECTORY

]

for directory in PROJECT_DIRECTORIES:
    directory.mkdir(parents=True, exist_ok=True)

###############################################################################
# DATABASE CONFIGURATION
###############################################################################

DATABASE = {

    "driver": "ODBC Driver 17 for SQL Server",

    "server": "localhost",

    "port": 1433,

    "database": "HealthcareClaims",

    "username": "sa",

    "password": "password123",

    "trusted_connection": False,

    "encrypt": False,

    "connection_timeout": 30,

    "command_timeout": 180,

    "pool_size": 10,

    "max_overflow": 20

}

###############################################################################
# DATABASE TABLES
###############################################################################

TABLE_CLAIMS = "claims"

TABLE_PATIENTS = "patients"

TABLE_PROVIDERS = "providers"

TABLE_PAYMENTS = "payments"

TABLE_INSURANCE = "insurance"

TABLE_DIAGNOSIS = "diagnosis"

TABLE_PROCEDURES = "procedures"

TABLE_HOSPITALS = "hospitals"

TABLE_MEMBERS = "members"

TABLE_CLAIM_STATUS = "claim_status"

TABLE_LOCATIONS = "locations"

###############################################################################
# INPUT DATASETS
###############################################################################

CLAIMS_FILE = INPUT_DIRECTORY / "claims.csv"

PATIENTS_FILE = INPUT_DIRECTORY / "patients.csv"

PROVIDERS_FILE = INPUT_DIRECTORY / "providers.csv"

PAYMENTS_FILE = INPUT_DIRECTORY / "payments.csv"

MEMBERS_FILE = INPUT_DIRECTORY / "members.csv"

HOSPITALS_FILE = INPUT_DIRECTORY / "hospitals.csv"

INSURANCE_FILE = INPUT_DIRECTORY / "insurance.csv"

DIAGNOSIS_FILE = INPUT_DIRECTORY / "diagnosis.csv"

PROCEDURES_FILE = INPUT_DIRECTORY / "procedures.csv"

###############################################################################
# OUTPUT FILES
###############################################################################

CLEANED_CLAIMS_FILE = OUTPUT_DIRECTORY / "cleaned_claims.csv"

VALIDATED_CLAIMS_FILE = OUTPUT_DIRECTORY / "validated_claims.csv"

MONTHLY_SUMMARY_FILE = OUTPUT_DIRECTORY / "monthly_summary.csv"

EXECUTIVE_REPORT_FILE = REPORT_DIRECTORY / "executive_report.xlsx"

KPI_REPORT_FILE = REPORT_DIRECTORY / "kpi_report.xlsx"

PROVIDER_REPORT_FILE = REPORT_DIRECTORY / "provider_performance.xlsx"

CLAIMS_REPORT_FILE = REPORT_DIRECTORY / "claims_analysis.xlsx"

DENIAL_REPORT_FILE = REPORT_DIRECTORY / "claim_denials.xlsx"

PAYMENT_REPORT_FILE = REPORT_DIRECTORY / "payment_summary.xlsx"

###############################################################################
# APPLICATION SETTINGS
###############################################################################

DEFAULT_DATE_FORMAT = "%Y-%m-%d"

DEFAULT_TIMESTAMP_FORMAT = "%Y-%m-%d %H:%M:%S"

DEFAULT_ENCODING = "utf-8"

DEFAULT_PAGE_SIZE = 100

DEFAULT_BATCH_SIZE = 5000

MAX_RECORDS_PER_BATCH = 100000

MAX_WORKER_THREADS = 4

AUTO_SAVE_INTERVAL_SECONDS = 300

AUTO_REFRESH_INTERVAL_SECONDS = 300

ENABLE_INCREMENTAL_PROCESSING = True

ENABLE_PARALLEL_PROCESSING = False

ENABLE_DUPLICATE_CHECK = True

ENABLE_NULL_VALIDATION = True

ENABLE_DATE_VALIDATION = True

ENABLE_AMOUNT_VALIDATION = True

###############################################################################
# POWER BI SETTINGS
###############################################################################

POWERBI_REPORT_NAME = "Healthcare Claims Performance Dashboard"

POWERBI_THEME = "Corporate"

ENABLE_DRILLTHROUGH = True

ENABLE_TOOLTIPS = True

ENABLE_BOOKMARKS = True

ENABLE_FILTER_PANE = True

ENABLE_DATA_EXPORT = True

DEFAULT_REFRESH_MODE = "Manual"

DEFAULT_CURRENCY = "USD"

CURRENCY_SYMBOL = "$"

DECIMAL_PRECISION = 2

THOUSAND_SEPARATOR = ","

###############################################################################
# HEALTHCARE BUSINESS CONSTANTS
###############################################################################

CLAIM_STATUS = [

    "Approved",

    "Denied",

    "Pending",

    "Processing",

    "Cancelled",

    "Rejected",

    "Reprocessed"

]

CLAIM_TYPES = [

    "Medical",

    "Dental",

    "Vision",

    "Behavioral",

    "Emergency",

    "Inpatient",

    "Outpatient",

    "Pharmacy"

]

PAYMENT_STATUS = [

    "Paid",

    "Pending",

    "Rejected",

    "Partially Paid",

    "Voided"

]

GENDER_VALUES = [

    "Male",

    "Female",

    "Other"

]

AGE_GROUPS = [

    "0-18",

    "19-30",

    "31-45",

    "46-60",

    "61-75",

    "76+"

]

###############################################################################
# SUPPORTED FILE TYPES
###############################################################################

SUPPORTED_INPUT_FORMATS = [

    ".csv",

    ".xlsx",

    ".xls"

]

SUPPORTED_EXPORT_FORMATS = [

    ".csv",

    ".xlsx",

    ".json"

]

SUPPORTED_IMAGE_FORMATS = [

    ".png",

    ".jpg",

    ".jpeg"

]

###############################################################################
# KPI CONFIGURATION
###############################################################################

KPI_DEFINITIONS = {

    "total_claims": "Total number of claims received.",

    "approved_claims": "Claims successfully approved.",

    "denied_claims": "Claims rejected after review.",

    "pending_claims": "Claims awaiting processing.",

    "processing_claims": "Claims currently under review.",

    "total_claim_amount": "Total monetary value of submitted claims.",

    "approved_claim_amount": "Total approved reimbursement amount.",

    "average_claim_amount": "Average amount per claim.",

    "average_processing_time": "Average claim processing duration.",

    "approval_rate": "Percentage of approved claims.",

    "denial_rate": "Percentage of denied claims.",

    "payment_rate": "Percentage of completed payments."

}

###############################################################################
# KPI THRESHOLDS
###############################################################################

HIGH_VALUE_CLAIM = 10000

MEDIUM_VALUE_CLAIM = 5000

LOW_VALUE_CLAIM = 1000

TARGET_APPROVAL_RATE = 95.0

TARGET_DENIAL_RATE = 5.0

TARGET_PROCESSING_DAYS = 10

###############################################################################
# DATA VALIDATION
###############################################################################

MANDATORY_COLUMNS = [

    "ClaimID",

    "PatientID",

    "ProviderID",

    "ClaimDate",

    "ClaimAmount",

    "ClaimStatus"

]

NUMERIC_COLUMNS = [

    "ClaimAmount",

    "ApprovedAmount",

    "PaymentAmount"

]

DATE_COLUMNS = [

    "ClaimDate",

    "ProcessedDate",

    "PaymentDate"

]

REMOVE_DUPLICATES = True

REMOVE_NEGATIVE_AMOUNTS = True

REMOVE_INVALID_DATES = True

REMOVE_NULL_CLAIM_IDS = True

REMOVE_NULL_PATIENT_IDS = True

REMOVE_NULL_PROVIDER_IDS = True

###############################################################################
# LOGGING
###############################################################################

LOG_LEVEL = "INFO"

LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

LOG_FILE = LOG_DIRECTORY / "application.log"

ERROR_LOG_FILE = LOG_DIRECTORY / "error.log"

###############################################################################
# EXPORT SETTINGS
###############################################################################

EXPORT_CSV = True

EXPORT_EXCEL = True

EXPORT_JSON = False

OVERWRITE_EXISTING_REPORTS = True

INCLUDE_REPORT_TIMESTAMP = True

###############################################################################
# REPORT SETTINGS
###############################################################################

REPORT_TITLE = "Healthcare Claims Performance Dashboard"

REPORT_AUTHOR = PROJECT_AUTHOR

REPORT_COMPANY = PROJECT_OWNER

REPORT_SUBJECT = "Healthcare Claims Analytics"

REPORT_LANGUAGE = "English"

###############################################################################
# DASHBOARD FILTER DEFAULTS
###############################################################################

DEFAULT_YEAR = datetime.now().year

DEFAULT_MONTH = "All"

DEFAULT_REGION = "All"

DEFAULT_PROVIDER = "All"

DEFAULT_STATUS = "All"

###############################################################################
# SQL SETTINGS
###############################################################################

SQL_FETCH_SIZE = 5000

SQL_COMMAND_TIMEOUT = 180

SQL_ENABLE_FAST_EXECUTION = True

###############################################################################
# PERFORMANCE SETTINGS
###############################################################################

ENABLE_MEMORY_OPTIMIZATION = True

ENABLE_QUERY_OPTIMIZATION = True

ENABLE_DATA_COMPRESSION = False

MAX_DATAFRAME_ROWS = 1000000

###############################################################################
# APPLICATION MESSAGES
###############################################################################

APPLICATION_START_MESSAGE = (
    "Healthcare Claims Performance Dashboard started successfully."
)

APPLICATION_COMPLETE_MESSAGE = (
    "Healthcare Claims Performance Dashboard completed successfully."
)

DATA_LOAD_SUCCESS = "Claims data loaded successfully."

DATA_VALIDATION_SUCCESS = "Data validation completed successfully."

REPORT_GENERATED_SUCCESS = "Reports generated successfully."

###############################################################################
# HELPER FUNCTIONS
###############################################################################

def get_database_connection_string():
    """
    Returns the SQL Server connection string.
    """

    return (
        f"DRIVER={{{DATABASE['driver']}}};"
        f"SERVER={DATABASE['server']},{DATABASE['port']};"
        f"DATABASE={DATABASE['database']};"
        f"UID={DATABASE['username']};"
        f"PWD={DATABASE['password']};"
    )


def ensure_project_directories():
    """
    Creates all required project directories if they do not exist.
    """

    for directory in PROJECT_DIRECTORIES:
        directory.mkdir(
            parents=True,
            exist_ok=True
        )


def get_timestamp():
    """
    Returns the current timestamp.
    """

    return datetime.now().strftime(
        DEFAULT_TIMESTAMP_FORMAT
    )


def print_project_information():
    """
    Displays basic project information.
    """

    print("=" * 70)
    print(PROJECT_NAME)
    print("=" * 70)
    print(f"Version      : {PROJECT_VERSION}")
    print(f"Author       : {PROJECT_AUTHOR}")
    print(f"Environment  : {APPLICATION_ENVIRONMENT}")
    print(f"Database     : {DATABASE['database']}")
    print(f"Generated On : {get_timestamp()}")
    print("=" * 70)


ensure_project_directories()