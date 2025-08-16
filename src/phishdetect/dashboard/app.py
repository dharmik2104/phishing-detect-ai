
import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Phishing Detection Dashboard", layout="wide")

st.title("Phishing Detection Dashboard")

log_path = Path(__file__).resolve().parents[2] / "data" / "processed" / "predictions.csv"
if log_path.exists():
    df = pd.read_csv(log_path)
    st.metric("Total Predictions", len(df))
    st.write(df.tail(50))
    counts = df["prediction"].value_counts().reset_index()
    counts.columns = ["prediction", "count"]
    st.bar_chart(counts.set_index("prediction"))
else:
    st.info("No predictions logged yet. Once you run the API and save predictions to data/processed/predictions.csv, they will appear here.")
