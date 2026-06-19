import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(42)

df = pd.DataFrame({
    "score": np.concatenate([
        np.random.normal(68, 10, 150).clip(0, 100),
        np.random.normal(75, 9, 100).clip(0, 100)   # 데이터 수 다름
    ]),
    "major": ["통계학과"] * 150 + ["컴퓨터공학과"] * 100
})

fig = px.histogram(
    df,
    x="score",
    color="major",
    barmode="overlay",
    nbins=20,
    histnorm="percent",
    title="학과별 점수 비율 분포",
    labels={"score": "점수", "major": "학과"}
)

fig.update_traces(opacity=0.7)

fig.show()
