import plotly.express as px

def eco_point_chart(df):
    if df.empty:
        return px.scatter(title="No report data yet.")
    df["timestamp"] = pd.to_datetime(df["timestamp"])
    return px.line(
        df, x="timestamp", y="crop",
        title="Farm Health Timeline",
        markers=True
    )

def issue_distribution(df):
    if df.empty:
        return px.pie(values=[1], names=["No Data"])
    return px.pie(df, names="issue", title="Common Farm Issues")