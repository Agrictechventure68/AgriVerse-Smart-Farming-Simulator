import dash_table

def report_table(df):
    if df.empty:
        return dash_table.DataTable(columns=[{"name": "No Reports", "id": "msg"}], data=[])
    return dash_table.DataTable(
        columns=[{"name": i, "id": i} for i in df.columns],
        data=df.to_dict("records"),
        style_table={'overflowX': 'auto'},
        page_size=10
    )