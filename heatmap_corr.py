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

# 통계학-확률론 상관 높게, 프로그래밍-통계학 낮게 설정
df_scores["확률론"] = df_scores["통계학"] * 0.7 + np.random.normal(0, 8, n)
df_scores["데이터분석"] = (df_scores["통계학"] + df_scores["프로그래밍"]) * 0.5 + np.random.normal(0, 7, n)

corr = df_scores.corr()
print(corr.round(2))
