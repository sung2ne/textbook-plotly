import plotly.express as px
import numpy as np
import pandas as pd
from plotly.subplots import make_subplots
import plotly.graph_objects as go

np.random.seed(3)
majors = ["A학과", "B학과", "C학과"]
n = 60
means = [72, 78, 68]
stds = [10, 7, 14]

data = []
for major, mean, std in zip(majors, means, stds):
    for s in np.random.normal(mean, std, n).clip(0, 100):
        data.append({"major": major, "score": s})

df = pd.DataFrame(data)

# 3개 차트를 나란히 배치
fig = make_subplots(
    rows=1, cols=3,
    subplot_titles=["히스토그램", "박스플롯", "바이올린"]
)

colors = px.colors.qualitative.Plotly

for i, major in enumerate(majors):
    d = df[df["major"] == major]["score"]
    color = colors[i]

    # 히스토그램
    fig.add_trace(
        go.Histogram(x=d, name=major, marker_color=color,
                     opacity=0.6, showlegend=(i == 0)),
        row=1, col=1
    )
    # 박스플롯
    fig.add_trace(
        go.Box(y=d, name=major, marker_color=color, showlegend=False),
        row=1, col=2
    )
    # 바이올린
    fig.add_trace(
        go.Violin(y=d, name=major, line_color=color,
                  box_visible=True, showlegend=False),
        row=1, col=3
    )

fig.update_layout(
    title="같은 데이터, 다른 차트",
    barmode="overlay",
    height=450
)

fig.show()
