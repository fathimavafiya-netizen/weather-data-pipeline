import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="Weather Dashboard", layout="wide")

st.title("🌦 Weather Data Dashboard")

# Connect to DB
conn = sqlite3.connect("weather.db")
df = pd.read_sql_query("SELECT * FROM weather", conn)

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sidebar filter
city = st.sidebar.selectbox("Select City", df["city"].unique())

filtered_df = df[df["city"] == city]

# Metrics
st.subheader("📌 Latest Data")
st.write(filtered_df.tail(1))

# Charts
st.subheader("📈 Temperature Trend")
st.line_chart(filtered_df["temperature"])

st.subheader("💧 Humidity Trend")
st.line_chart(filtered_df["humidity"])

# Full data
st.subheader("📄 Full Data")
st.dataframe(filtered_df)