import streamlit as st
import plotly.express as px
from utils.loader import load_data

st.set_page_config(page_title="Orders", layout="wide")
st.title("Orders breakdown")

df = load_data()

subcats = (
    df.groupby("Sub-Category", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
)

fig = px.bar(
    subcats, x="Sales", y="Sub-Category",
    orientation="h", title="Sales by sub-category",
    color_discrete_sequence=["#185FA5"],
).update_layout(plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)")

st.plotly_chart(fig, use_container_width=True)

st.dataframe(
    df[["Order Date", "Category", "Sub-Category", "Sales", "Profit", "Region"]]
    .sort_values("Order Date", ascending=False),
    use_container_width=True,
)