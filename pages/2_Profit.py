import streamlit as st
import plotly.express as px
from utils.loader import load_data
from charts.bar import profit_by_region

st.set_page_config(page_title="Profit", layout="wide")
st.title("Profit analysis")

df = load_data()

with st.sidebar:
    st.header("Filters")
    segments = st.multiselect(
        "Segment",
        options=df["Segment"].unique(),
        default=df["Segment"].unique(),
    )

filtered = df[df["Segment"].isin(segments)]

col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(profit_by_region(filtered), use_container_width=True)
with col2:
    scatter = px.scatter(
        filtered, x="Sales", y="Profit",
        color="Category", size="Quantity",
        title="Sales vs profit",
        color_discrete_sequence=["#185FA5", "#1D9E75", "#BA7517"],
    ).update_layout(plot_bgcolor="rgba(0,0,0,0)",
                    paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(scatter, use_container_width=True)