import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(0)
n = 180

df = pd.DataFrame({
    "score": np.concatenate([
        np.random.normal(70, 13, n).clip(0, 100),
        np.random.normal(76, 11, n).clip(0, 100)
    ]),
    "exam": ["중간고사"] * n + ["기말고사"] * n
})

fig = px.histogram(
    df,
    x="score",
    color="exam",
    barmode="overlay",
    nbins=20,
    histnorm="percent",
    marginal="box",
    title="중간고사 vs 기말고사 점수 분포",
    labels={"score": "점수 (%)", "exam": "시험", "percent": "비율 (%)"}
)

fig.update_traces(opacity=0.65)

fig.update_layout(
    xaxis_title="점수",
    yaxis_title="비율 (%)"
)

fig.show()
