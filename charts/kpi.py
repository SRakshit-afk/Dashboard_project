import streamlit as st

def render_kpis(df):
    total_sales   = df["Sales"].sum()
    total_profit  = df["Profit"].sum()
    total_orders  = df["Order ID"].nunique()
    margin        = (total_profit / total_sales) * 100

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total sales",    f"${total_sales:,.0f}")
    c2.metric("Total profit",   f"${total_profit:,.0f}")
    c3.metric("Orders",         f"{total_orders:,}")
    c4.metric("Profit margin",  f"{margin:.1f}%")