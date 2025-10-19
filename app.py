# %%

import dash
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

# Load dataset
df = px.data.stocks()

# Initialize app
app = Dash(__name__)

# App layout
app.layout = html.Div(
    [
        html.H2("Tech Stock Prices Over Time"),
        dcc.Dropdown(
            id="stock-dropdown",
            options=[
                {"label": col, "value": col} for col in df.columns if col != "date"
            ],
            value=["GOOG", "AAPL"],  # default selection
            multi=True,
            clearable=False,
            style={"width": "60%"},
        ),
        dcc.Graph(id="stock-graph"),
    ]
)


# Callback to update the figure
@app.callback(Output("stock-graph", "figure"), Input("stock-dropdown", "value"))
def update_graph(selected_stocks):
    fig = px.line(
        df,
        x="date",
        y=selected_stocks,
        title=f"Selected Stocks: {', '.join(selected_stocks)}",
    )
    fig.update_layout(xaxis_title="Date", yaxis_title="Price (USD)")
    return fig


# Run the app
app.run(debug=True, port=8080)


# %%
