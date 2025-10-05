import streamlit as st
import pandas as pd

st.title("Fraud Detection in Video Calls")

df = pd.read_csv("clustered_output.csv")
st.dataframe(df)


