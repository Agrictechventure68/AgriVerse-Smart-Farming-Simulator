from dash import Dash, html, dcc
from dashboard.utils.loader import load_reports
from dashboard.components.charts import eco_point_chart, issue_distribution
from dashboard.components.tables import rqeport_table
from dashboard.components.summary_cards import summary_cards

app = Dash(_name_, title="AgriVerse AI Dashboard")

df = load_reports()

app.layout = html.Div([
    html.H1("🌾 AgriVerse Smart Farming Dashboard", style={"textAlign": "center"}),

    summary_cards(df),

    html.Div([
        dcc.Graph(figure=eco_point_chart(df)),
        dcc.Graph(figure=issue_distribution(df))
    ]),

    html.H3("📋 Diagnosis Reports"),
    report_table(df)
])

if _name_ == "_main_":
    app.run_server(debug=True, port=8050)