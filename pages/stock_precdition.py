import pandas as pd 
import streamlit as st
import datetime
import plotly.graph_objects as g
import ta
import yfinance as yf
st.set_page_config(
    page_title="stock Analysis",
    page_icon="heavy_dollar_sign:",
    layout="wide",
    initial_sidebar_state="expanded",
)   