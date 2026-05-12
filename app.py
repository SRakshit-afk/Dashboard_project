import streamlit as st

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.title("Sales dashboard")
st.markdown(
    "Use the sidebar to navigate between **Sales**, **Profit**, and **Orders**. "
    "Each page has its own filters."
)