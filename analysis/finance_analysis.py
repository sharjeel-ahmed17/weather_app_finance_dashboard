import plotly.graph_objects as go

def plot_stock(df, symbol):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df.index, y=df['Close'], mode='lines', name='Close', line=dict(color='green')))
    fig.add_trace(go.Scatter(x=df.index, y=df['Open'], mode='lines', name='Open', line=dict(color='blue', dash='dot')))

    fig.update_layout(
        title=f"{symbol.upper()} Stock Prices",
        xaxis_title="Datetime",
        yaxis_title="Price ($)",
        legend=dict(x=0, y=1)
    )
    return fig
