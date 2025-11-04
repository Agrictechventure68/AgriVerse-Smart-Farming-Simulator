from dash import html

def summary_cards(df):
    total = len(df)
    crops = df["crop"].nunique() if not df.empty else 0
    issues = df["issue"].nunique() if not df.empty else 0

    return html.Div([
        html.Div(f"🌾 Total Reports: {total}", className="card"),
        html.Div(f"🌱 Unique Crops: {crops}", className="card"),
        html.Div(f"🐛 Detected Issues: {issues}", className="card")
    ], className="cards-container")