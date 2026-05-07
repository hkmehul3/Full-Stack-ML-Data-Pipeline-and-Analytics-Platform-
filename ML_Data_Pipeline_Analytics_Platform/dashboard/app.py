import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="ML Analytics Dashboard", layout="wide")

DATA_PATH = Path("data/processed_events.csv")

st.title("Full-Stack ML Data Pipeline and Analytics Dashboard")

if not DATA_PATH.exists():
    st.warning("Processed data not found. Run the ETL pipeline first.")
    st.stop()

df = pd.read_csv(DATA_PATH)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", f"{len(df):,}")
col2.metric("Unique Users", f"{df['user_id'].nunique():,}")
col3.metric("Conversion Rate", f"{df['converted'].mean() * 100:.2f}%")
col4.metric("Avg Cart Value", f"₹{df['cart_value'].mean():.2f}")

st.subheader("Processed Event Data")
st.dataframe(df.head(100))

st.subheader("Conversion by Traffic Source")
source_chart = df.groupby("traffic_source")["converted"].mean().reset_index()
st.bar_chart(source_chart.set_index("traffic_source"))

st.subheader("Average Engagement by Device")
device_chart = df.groupby("device")["engagement_score"].mean().reset_index()
st.bar_chart(device_chart.set_index("device"))
