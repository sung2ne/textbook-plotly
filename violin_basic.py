import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(1)
majors = ["통계학과", "컴퓨터공학과", "수학과", "경영학과", "물리학과"]
n_per = 80
means = [72, 78, 74, 70, 76]
stds = [10, 9, 11, 12, 8]

data = []
for major, mean, std in zip(majors, means, stds):
    for s in np.random.normal(mean, std, n_per).clip(0, 100):
        data.append({"major": major, "score": s})

df = pd.DataFrame(data)

fig = px.violin(
    df,
    x="major",
    y="score",
    color="major",
    box=True,           # 내부에 박스플롯도 표시
    points="outliers",
    title="학과별 성적 분포 (바이올린)",
    labels={"major": "학과", "score": "점수"}
)

fig.show()
