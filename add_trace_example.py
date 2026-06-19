import plotly.express as px
import plotly.graph_objects as go
import numpy as np

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    opacity=0.5
)

# 평균 sepal_length를 나타내는 수평선 트레이스 추가
mean_y = df["sepal_length"].mean()
fig.add_trace(
    go.Scatter(
        x=[df["sepal_width"].min(), df["sepal_width"].max()],
        y=[mean_y, mean_y],
        mode="lines",
        name=f"평균 ({mean_y:.2f})",
        line=dict(color="black", dash="dash")
    )
)

fig.show()
