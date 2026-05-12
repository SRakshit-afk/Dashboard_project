import streamlit as st
from utils.loader import load_data
from charts.kpi import render_kpis
from charts.bar import sales_by_category
from charts.line import sales_over_time

st.set_page_config(page_title="Sales", layout="wide")
st.title("Sales overview")

df = load_data()

# ── Sidebar filters ──────────────────────────────────────────
with st.sidebar:
    st.header("Filters")
    regions = st.multiselect(
        "Region",
        options=df["Region"].unique(),
        default=df["Region"].unique(),
    )
    years = st.multiselect(
        "Year",
        options=sorted(df["Order Date"].dt.year.unique()),
        default=sorted(df["Order Date"].dt.year.unique()),
    )
    categories = st.multiselect(
        "Category",
        options=df["Category"].unique(),
        default=df["Category"].unique(),
    )

# ── Apply filters ─────────────────────────────────────────────
filtered = df[
    df["Region"].isin(regions) &
    df["Order Date"].dt.year.isin(years) &
    df["Category"].isin(categories)
]

# ── KPI row ───────────────────────────────────────────────────
render_kpis(filtered)

st.divider()

# ── Charts ────────────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    st.plotly_chart(sales_by_category(filtered), use_container_width=True)
with col2:
    st.plotly_chart(sales_over_time(filtered), use_container_width=True)

# ── Raw data toggle ───────────────────────────────────────────
with st.expander("View raw data"):
    st.dataframe(filtered, use_container_width=True)