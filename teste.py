import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="DashCovid",
    layout="wide"
)

df = pd.read_csv('/content/covid.csv')
