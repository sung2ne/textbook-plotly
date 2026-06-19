import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

df = px.data.tips()
day_order = ["Thur", "Fri", "Sat", "Sun"]

# 1. 요일별 평균 팁
day_avg = df.groupby("day")["tip"].mean().reset_index()
day_avg.columns = ["day", "평균팁"]
day_avg = day_avg.set_index("day").reindex(day_order).reset_index()

# 2. 요일 × 성별 총 팁
day_sex = df.groupby(["day", "sex"])["tip"].sum().reset_index()
day_sex.columns = ["day", "sex", "총팁"]

# 3. 서브플롯으로 한 화면에 배치
fig = make_subplots(
    rows=1, cols=2,
    subplot_titles=["요일별 평균 팁", "요일·성별 총 팁"]
)

# 왼쪽: 막대 그래프
for _, row in day_avg.iterrows():
    fig.add_trace(
        go.Bar(x=[row["day"]], y=[row["평균팁"]], name=row["day"], showlegend=False),
        row=1, col=1
    )

# 오른쪽: 그룹 막대 그래프
for sex in ["Male", "Female"]:
    subset = day_sex[day_sex["sex"] == sex]
    subset = subset.set_index("day").reindex(day_order).reset_index()
    fig.add_trace(
        go.Bar(x=subset["day"], y=subset["총팁"], name=sex),
        row=1, col=2
    )

fig.update_layout(
    title="Tips 데이터 집계 분석",
    barmode="group",
    height=400
)
fig.show()
