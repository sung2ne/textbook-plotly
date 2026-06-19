import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(5)
majors = ["통계학과", "컴퓨터공학과", "수학과"]
n = 60

data = []
for major, mean_m, mean_f in zip(
    majors,
    [74, 79, 72],
    [70, 76, 75]
):
    for s in np.random.normal(mean_m, 10, n).clip(0, 100):
        data.append({"major": major, "score": s, "gender": "남"})
    for s in np.random.normal(mean_f, 10, n).clip(0, 100):
        data.append({"major": major, "score": s, "gender": "여"})

df = pd.DataFrame(data)

fig = px.violin(
    df,
    x="major",
    y="score",
    color="gender",
    violinmode="group",
    box=True,
    title="학과 및 성별 성적 분포",
    labels={"major": "학과", "score": "점수", "gender": "성별"}
)

fig.show()
