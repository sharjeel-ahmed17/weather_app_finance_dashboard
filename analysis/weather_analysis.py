import plotly.graph_objects as go

def plot_forecast(df, city):
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=df['Datetime'], y=df['Temperature (°C)'],
                             mode='lines+markers', name='Temp', line=dict(color='red')))
    fig.add_trace(go.Scatter(x=df['Datetime'], y=df['Feels Like (°C)'],
                             mode='lines+markers', name='Feels Like', line=dict(color='orange')))
    fig.add_trace(go.Scatter(x=df['Datetime'], y=df['Humidity (%)'],
                             mode='lines+markers', name='Humidity', yaxis='y2', line=dict(color='blue')))

    fig.update_layout(
        title=f"5-Day Forecast for {city.title()}",
        xaxis_title="Datetime",
        yaxis=dict(title="Temperature (°C)", side="left"),
        yaxis2=dict(title="Humidity (%)", overlaying="y", side="right", range=[0,100]),
        legend=dict(x=0, y=1)
    )
    return fig
