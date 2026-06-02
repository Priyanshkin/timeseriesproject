import pandas as pd 
import streamlit as st
import datetime
import plotly.graph_objects as go
import plotly.express as ex
import ta
import yfinance as yf
from pages.utils.plotly_table import stock_table
st.set_page_config(
    page_title="stock Analysis",
    page_icon="heavy_dollar_sign:",
    layout="wide",
    initial_sidebar_state="expanded",
)              
st.title("stock Analysis")
col1,col2,col3=st.columns(3)
today=datetime.date.today()
with col1:
    ticker=st.text_input("Stock Ticker","Tsla")
with col2:
    start_date=st.date_input("Chose Start Date",datetime.date(today.year-1,today.month,today.day))
with col3:
    end_date=st.date_input("Chose end Date",datetime.date(today.year,today.month,today.day))
st.subheader(ticker)
stock=yf.Ticker(ticker)
st.write(stock.info["longBusinessSummary"])
st.write("Sector:",stock.info["sector"])
st.write("Employees Status:",stock.info["fullTimeEmployees"])
st.write("Source",stock.info["website"])
col1,col2=st.columns(2)
with col1:
    df=pd.DataFrame(index=["Market Cap","Bete","Eps","PE Ratio"])
    df['']=[stock.info["marketCap"],stock.info["beta"],stock.info["trailingEps"],stock.info["trailingPE"]]
    data=stock.history(period="2d")
    table=stock_table(df)
    st.plotly_chart(table)
with col2:
    df=pd.DataFrame(index=['Quick Ratio','Revenue per share','profit Margin','Debt to Equity','Return on Equity'])
    df['']=[stock.info['quickRatio'],stock.info['revenuePerShare'],stock.info['profitMargins'],stock.info['debtToEquity'],stock.info['returnOnEquity']]
    table=stock_table(df)
    st.plotly_chart(table)
data=yf.download(ticker,start=start_date,end=end_date)
col1,col2,col3=st.columns(3)
daily_change=data['Close'].iloc[-1]-data['Close'].iloc[-2]
col1.metric("Daily Change",str(round(data['Close'].iloc[-1],2)),str(round(daily_change)))
last_10_days=data.tail(10).sort_index(ascending=False)
table_10=stock_table(last_10_days)
st.markdown("## 10 Days Data")
st.plotly_chart(table_10,use_container_width=True)
col1,col2,col3,col4,col5,col6,col7,col8=st.columns([1,1,1,1,1,1,1,1])
num_period=''
with col1:
    if st.button("5D"):
        num_period='5d'
with col2:
    if st.button("1M"):
        num_period='1mo'
with col3:
    if st.button("6M"):
        num_period='6mo'
with col4:
    if st.button("YTD"):
        num_period='ytd'
with col5:
    if st.button("1Y"):
        num_period='1y'
with col6:
    if st.button("5Y"):
        num_period='5y'
col1,col2,col3=st.columns([1,1,4])
with col1:
    chart_type=st.selectbox("",["Candle","Line"])
with col2:
    if chart_type=='Candle':
        indicator=st.selectbox('',['RSI','MACD'])
    else:
        indicator=st.selectbox('',['RSI','Moving Average','MACD'])

# making a line chart or candle chart
ticker_=yf.Ticker(ticker)
new_data=ticker_.history(period='max')
data1=ticker_.history(period='max')
if num_period=='':
    if chart_type=='Candle' and indicator=="RSI":
        st.plotly_chart(candlesstick(data1,'1y'),use_container_width=True)
        st.plotly_chart(RSI(data1,'1y'),use_container_width=True)
    if chart_type=='Line' and indicator=="RSI":
        st.plotly_chart(close_chart(data1,'1y'),use_container_width=True)
        st.plotly_chart(RSI(data1,'1y'),use_container_width=True)
    if chart_type=='Line' and indicator=="Moving Average":
        st.plotly_chart(Moving_average(data1,'1y'),use_container_width=True)
        st.plotly_chart(close_chart(data1,'1y'),use_container_width=True)
else:
    if chart_type=='Candle' and indicator=="RSI":
        st.plotly_chart(candlesstick(new_data,num_period),use_container_width=True)
        st.plotly_chart(RSI(new_data,'1y'),use_container_width=True)
    if chart_type=='Line' and indicator=="RSI":
        st.plotly_chart(close_chart(data1,num_period),use_container_width=True)
        st.plotly_chart(RSI(new_data,num_period),use_container_width=True)
    if chart_type=='Line' and indicator=="Moving Average":
        st.plotly_chart(Moving_average(new_data,num_period),use_container_width=True)
        st.plotly_chart(close_chart(new_data,num_period),use_container_width=True)                           
fig=ex.line)