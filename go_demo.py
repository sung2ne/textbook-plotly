import plotly.graph_objects as go

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=["1월", "2월", "3월", "4월", "5월", "6월"],
    y=[2.1, 4.3, 9.8, 15.6, 20.2, 24.7],
    mode="lines+markers",
    name="기온",
    line=dict(color="steelblue", width=2)
))

fig.update_layout(
    title="월별 기온",
    xaxis_title="월",
    yaxis_title="기온 (°C)"
)

fig.show()
