from pathlib import Path
import pandas as pd

RAW_DATA_PATH = Path("data/raw_events.csv")
PROCESSED_DATA_PATH = Path("data/processed_events.csv")

def extract_data():
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError("Raw dataset not found at data/raw_events.csv")
    return pd.read_csv(RAW_DATA_PATH)

def transform_data(df):
    df = df.copy()

    df["session_duration"] = df["session_duration"].fillna(df["session_duration"].median())
    df["pages_viewed"] = df["pages_viewed"].fillna(1)
    df["cart_value"] = df["cart_value"].fillna(0)
    df["previous_purchases"] = df["previous_purchases"].fillna(0)

    df = df[df["session_duration"] >= 0]
    df = df[df["pages_viewed"] > 0]
    df = df[df["cart_value"] >= 0]

    df["engagement_score"] = (
        df["session_duration"] * 0.4 +
        df["pages_viewed"] * 0.3 +
        df["previous_purchases"] * 0.3
    )

    return df

def load_data(df):
    PROCESSED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA_PATH, index=False)

def run_pipeline():
    df = extract_data()
    transformed_df = transform_data(df)
    load_data(transformed_df)

    print(f"Pipeline completed successfully. Processed {len(transformed_df)} records.")

if __name__ == "__main__":
    run_pipeline()
