import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(1)
data = []
for major, mean, std in zip(
    ["통계학과", "컴퓨터공학과", "수학과"],
    [72, 78, 74],
    [10, 9, 11]
):
    for s in np.random.normal(mean, std, 50).clip(0, 100):
        data.append({"major": major, "score": s})

df = pd.DataFrame(data)

fig = px.box(
    df,
    x="major",
    y="score",
    color="major",
    points="all",
    title="학과별 성적 분포 (개별 데이터 포함)",
    labels={"major": "학과", "score": "점수"}
)

fig.show()
