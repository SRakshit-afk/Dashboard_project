import plotly.express as px

def sales_by_category(df):
    grouped = df.groupby("Category", as_index=False)["Sales"].sum()
    return px.bar(
        grouped, x="Category", y="Sales",
        color="Category",
        color_discrete_sequence=["#185FA5", "#1D9E75", "#BA7517"],
        text_auto=".2s", title="Sales by category",
    ).update_layout(showlegend=False,
                    plot_bgcolor="rgba(0,0,0,0)",
                    paper_bgcolor="rgba(0,0,0,0)")

def profit_by_region(df):
    grouped = df.groupby("Region", as_index=False)["Profit"].sum()
    return px.bar(
        grouped, x="Profit", y="Region", orientation="h",
        color="Profit",
        color_continuous_scale=["#F09595", "#ffffff", "#5DCAA5"],
        color_continuous_midpoint=0, title="Profit by region",
    ).update_layout(coloraxis_showscale=False,
                    plot_bgcolor="rgba(0,0,0,0)",
                    paper_bgcolor="rgba(0,0,0,0)")