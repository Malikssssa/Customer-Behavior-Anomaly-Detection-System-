import pandas as pd
import numpy as np
from config import (
    CLEAN_USER_METADATA_FILE,
    CLEAN_DAILY_ACTIVITY_FILE,
    CLEAN_SUPPORT_LOGS_FILE,
    OUTPUT_DIR
)
import os


def load_clean_data():
    users = pd.read_csv(CLEAN_USER_METADATA_FILE)
    activity = pd.read_csv(CLEAN_DAILY_ACTIVITY_FILE)
    support = pd.read_csv(CLEAN_SUPPORT_LOGS_FILE)

    return users, activity, support


def create_behavior_features(activity):
    # Convert date if exists
    if "date" in activity.columns:
        activity["date"] = pd.to_datetime(activity["date"], errors="coerce")

    # Aggregate behavior metrics per user
    behavior_features = (
        activity.groupby("user_id")
        .agg(
            avg_sessions=("sessions_count", "mean"),
            avg_time_spent=("time_spent_minutes", "mean"),
            avg_pages_viewed=("pages_viewed", "mean"),
            avg_actions=("actions_count", "mean"),
            avg_session_duration=("avg_session_duration", "mean"),
            total_sessions=("sessions_count", "sum"),
        )
        .reset_index()
    )

    return behavior_features


def create_support_features(support):
    # Convert date if exists
    if "date" in support.columns:
        support["date"] = pd.to_datetime(support["date"], errors="coerce")

    support_features = (
        support.groupby("user_id")
        .agg(
            total_tickets=("ticket_id", "count"),
            avg_resolution_time=("resolution_time_hours", "mean"),
            avg_sentiment=("sentiment_score", "mean"),
        )
        .reset_index()
    )

    return support_features


def merge_all_features(users, behavior, support):
    df = users.merge(behavior, on="user_id", how="left")
    df = df.merge(support, on="user_id", how="left")

    # Fill missing values
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)

    return df


def run_feature_engineering():
    print("Loading cleaned datasets...")
    users, activity, support = load_clean_data()

    print("Creating behavior features...")
    behavior_features = create_behavior_features(activity)

    print("Creating support features...")
    support_features = create_support_features(support)

    print("Merging all features...")
    final_features = merge_all_features(users, behavior_features, support_features)

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    output_path = os.path.join(OUTPUT_DIR, "final_feature_dataset.csv")
    final_features.to_csv(output_path, index=False)

    print("Feature engineering completed.")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    run_feature_engineering()

