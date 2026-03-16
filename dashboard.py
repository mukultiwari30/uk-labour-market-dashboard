import streamlit as st
import pandas as pd
import requests
import plotly.express as px

# ---- Fetch ONS API Example (Unemployment) ----
def get_ons_timeseries(series_id):
    url = f"https://api.ons.gov.uk/timeseries/{series_id}/dataset/lms/data"
    response = requests.get(url)
    data = response.json()
    df = pd.DataFrame(data["months"])
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date")

unemployment_df = get_ons_timeseries("MGSX")

# ---- Load Excel Data ----
excel_df = pd.read_excel("monthly_data.xlsx")

# ---- Streamlit Dashboard ----
st.title("UK Labour Market Dashboard")

st.header("Unemployment Rate (ONS API)")
fig1 = px.line(unemployment_df, x="date", y="value", title="Unemployment Rate (%)")
st.plotly_chart(fig1)

st.header("Your Monthly Excel Data")
fig2 = px.bar(excel_df, x=excel_df.columns[0], y=excel_df.columns[1], title="Custom Data")
st.plotly_chart(fig2)

st.subheader("Raw Monthly Excel Data")
st.dataframe(excel_df)
