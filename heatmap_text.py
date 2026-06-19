import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(7)
n = 100

df_scores = pd.DataFrame({
    "통계학": np.random.normal(72, 10, n),
    "확률론": np.random.normal(70, 11, n),
    "선형대수": np.random.normal(68, 12, n),
    "프로그래밍": np.random.normal(75, 9, n),
    "데이터분석": np.random.normal(73, 10, n)
})

df_scores["확률론"] = df_scores["통계학"] * 0.7 + np.random.normal(0, 8, n)
df_scores["데이터분석"] = (df_scores["통계학"] + df_scores["프로그래밍"]) * 0.5 + np.random.normal(0, 7, n)

corr = df_scores.corr()

fig = px.imshow(
    corr,
    title="과목 간 상관관계 히트맵",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    text_auto=".2f"  # 소수점 2자리로 값 표시
)

fig.show()
