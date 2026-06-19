import plotly.graph_objects as go
import numpy as np

N = 100_000
x = np.random.randn(N)
y = np.random.randn(N)

fig = go.Figure(
    data=go.Scattergl(
        x=x,
        y=y,
        mode="markers",
        marker=dict(size=3, opacity=0.5)
    )
)
fig.update_layout(title=f"{N:,}개 데이터 포인트 (WebGL)")
fig.show()
