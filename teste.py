import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="DashCovid",
    layout="wide"
)

st.title('DASHCOVID: Um dashboard sobre dados de Covid-19 - ano 2010')

df = pd.read_csv('/content/covid.csv')
