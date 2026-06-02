import streamlit as st
st.set_page_config(
    page_title="Tradding app",
    page_icon="heavy_dollar_sign:",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.title("Trading guide app")
st.header("we provide the great plaitform for traders")
#image 

st.markdown("### we provide the following services")
st.write("closing stock price")
st.write("opening stock price")
#make a sidebar 
sidebar=st.sidebar