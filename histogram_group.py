import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(42)
n = 150

df = pd.DataFrame({
    "score": np.concatenate([
        np.random.normal(68, 10, n).clip(0, 100),   # 통계학과
        np.random.normal(75, 9, n).clip(0, 100)     # 컴퓨터공학과
    ]),
    "major": ["통계학과"] * n + ["컴퓨터공학과"] * n
})

fig = px.histogram(
    df,
    x="score",
    color="major",
    barmode="overlay",
    nbins=25,
    title="학과별 점수 분포 비교",
    labels={"score": "점수", "major": "학과"}
)

fig.update_traces(opacity=0.7)

fig.show()
