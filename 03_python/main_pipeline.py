import pandas as pd
import numpy as np
from config import OUTPUT_DIR, Z_SCORE_THRESHOLD, INACTIVITY_DAYS_THRESHOLD, PERCENT_DROP_THRESHOLD
import os


def load_feature_data():
    path = os.path.join(OUTPUT_DIR, "final_feature_dataset.csv")
    return pd.read_csv(path)


def compute_z_scores(df, columns):
    for col in columns:
        z_col = f"{col}_zscore"
        df[z_col] = (df[col] - df[col].mean()) / df[col].std()
    return df


def flag_anomalies(df):
    df["high_support_risk"] = df["total_tickets"] > df["total_tickets"].mean()
    df["negative_sentiment_risk"] = df["avg_sentiment"] < 0
    df["low_engagement_risk"] = df["avg_time_spent"] < df["avg_time_spent"].mean()
    df["low_sessions_risk"] = df["avg_sessions"] < df["avg_sessions"].mean()

    return df


def create_risk_score(df):
    risk_cols = [
        "high_support_risk",
        "negative_sentiment_risk",
        "low_engagement_risk",
        "low_sessions_risk"
    ]

    df["risk_score"] = df[risk_cols].sum(axis=1)

    df["risk_level"] = pd.cut(
        df["risk_score"],
        bins=[-1, 1, 2, 4],
        labels=["Low Risk", "Medium Risk", "High Risk"]
    )

    return df


def run_pipeline():
    print("Loading feature dataset...")
    df = load_feature_data()

    print("Computing Z-scores...")
    numeric_cols = ["avg_sessions", "avg_time_spent", "total_tickets", "avg_resolution_time"]
    df = compute_z_scores(df, numeric_cols)

    print("Flagging anomalies...")
    df = flag_anomalies(df)

    print("Assigning risk levels...")
    df = create_risk_score(df)

    output_path = os.path.join(OUTPUT_DIR, "dashboard_ready_dataset.csv")
    df.to_csv(output_path, index=False)

    print("Pipeline completed.")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    run_pipeline()


