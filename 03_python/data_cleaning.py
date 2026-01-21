import pandas as pd
import numpy as np
import os
from config import (
    USER_METADATA_FILE,
    DAILY_ACTIVITY_FILE,
    SUPPORT_LOGS_FILE,
    CLEAN_USER_METADATA_FILE,
    CLEAN_DAILY_ACTIVITY_FILE,
    CLEAN_SUPPORT_LOGS_FILE,
)

def clean_user_metadata():
    df = pd.read_csv(USER_METADATA_FILE)

    df.columns = df.columns.str.lower().str.strip()
    df.drop_duplicates(inplace=True)

    if "signup_date" in df.columns:
        df["signup_date"] = pd.to_datetime(df["signup_date"], errors="coerce")

    df.to_csv(CLEAN_USER_METADATA_FILE, index=False)
    print("User metadata cleaned.")

def clean_daily_activity():
    df = pd.read_csv(DAILY_ACTIVITY_FILE)

    df.columns = df.columns.str.lower().str.strip()
    df.drop_duplicates(inplace=True)

    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)

    df.to_csv(CLEAN_DAILY_ACTIVITY_FILE, index=False)
    print("Daily activity cleaned.")

def clean_support_logs():
    df = pd.read_csv(SUPPORT_LOGS_FILE)

    df.columns = df.columns.str.lower().str.strip()
    df.drop_duplicates(inplace=True)

    if "ticket_date" in df.columns:
        df["ticket_date"] = pd.to_datetime(df["ticket_date"], errors="coerce")

    df.to_csv(CLEAN_SUPPORT_LOGS_FILE, index=False)
    print("Support logs cleaned.")

def run_all_cleaning():
    clean_user_metadata()
    clean_daily_activity()
    clean_support_logs()
    print("All datasets cleaned successfully.")

if __name__ == "__main__":
    run_all_cleaning()
