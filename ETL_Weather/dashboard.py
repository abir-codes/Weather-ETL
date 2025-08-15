import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime,timedelta
from weather import api_call
from api_data_cleaning import api_clean
from csv_data_cleaning import csv_clean

conn = sqlite3.connect("Weather_data.db")
cursor = conn.cursor()

csv_clean()
api_call()
api_clean()

today = datetime.today()

st.title("Weather Dasboard")

st.subheader("Last 7 days weather analysis:")
df = pd.read_sql("SELECT * FROM Weather",conn)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df[df["Date"] >= today - timedelta(days =7)]
df = df.drop(columns=["ID"])
df["Date"] = df["Date"].dt.date
st.dataframe(df.reset_index(drop=True))

st.subheader("Last Month weather analysis:")
df = pd.read_sql("SELECT * FROM Weather",conn)
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
df = df[df["Date"] >= today - timedelta(days =30)]
df = df.drop(columns=["ID"])
df["Date"] = df["Date"].dt.date
st.dataframe(df.reset_index(drop=True))
