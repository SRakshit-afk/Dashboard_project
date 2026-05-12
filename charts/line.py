import plotly.express as px

def sales_over_time(df):
    monthly = (
        df.set_index("Order Date")
        .resample("ME")["Sales"]
        .sum()
        .reset_index()
    )
    return px.line(
        monthly, x="Order Date", y="Sales",
        line_shape="spline", title="Monthly sales trend",
        color_discrete_sequence=["#185FA5"],
    ).update_traces(line_width=2.5
    ).update_layout(plot_bgcolor="rgba(0,0,0,0)",
                    paper_bgcolor="rgba(0,0,0,0)")