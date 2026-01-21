import os

# Base Project Paths

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, "01_raw_data")
CLEAN_DATA_DIR = os.path.join(BASE_DIR, "02_cleaned_data")
OUTPUT_DIR = os.path.join(BASE_DIR, "06_outputs")


# Raw Data Files

USER_METADATA_FILE = os.path.join(RAW_DATA_DIR, "user_metadata.csv")
DAILY_ACTIVITY_FILE = os.path.join(RAW_DATA_DIR, "user_daily_activity.csv")
SUPPORT_LOGS_FILE = os.path.join(RAW_DATA_DIR, "support_logs.csv")


# Cleaned Data Files

CLEAN_USER_METADATA_FILE = os.path.join(CLEAN_DATA_DIR, "clean_user_metadata.csv")
CLEAN_DAILY_ACTIVITY_FILE = os.path.join(CLEAN_DATA_DIR, "clean_user_daily_activity.csv")
CLEAN_SUPPORT_LOGS_FILE = os.path.join(CLEAN_DATA_DIR, "clean_support_logs.csv")


# Rolling Window Sizes (Days)

ROLLING_WINDOWS = [3, 7, 14]


# Anomaly Thresholds 

Z_SCORE_THRESHOLD = 3
PERCENT_DROP_THRESHOLD = 0.6   # 60% drop
INACTIVITY_DAYS_THRESHOLD = 5


# Columns

USER_ID_COL = "user_id"
DATE_COL = "date"


# Debug Mode

DEBUG = True



