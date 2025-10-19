# %%
import plotly.express as px

# Load built-in time series dataset
df = px.data.stocks()

print(df.head())

# Create a simple time series plot
fig = px.line(
    df,
    x="date",
    # y=["GOOG", "AAPL", "AMZN", "FB", "NFLX", "MSFT"],
    y=["GOOG"],
    title="Tech Stock Prices Over Time",
)

fig.update_layout(xaxis_title="Date", yaxis_title="Price (USD)", legend_title="Company")

fig.show()


# %%
