import plotly.express as px
import pandas as pd

# 2022~2024년 월별 매출 (단위: 만원)
months = pd.date_range("2022-01-01", "2024-12-01", freq="MS")
import numpy as np

np.random.seed(42)
base = [800, 750, 900, 950, 1100, 1300, 1200, 1250, 1100, 950, 1000, 1500]
sales = []
for year_offset in range(3):
    for m_val in base:
        sales.append(int(m_val * (1 + year_offset * 0.12) + np.random.randint(-50, 50)))

df = pd.DataFrame({
    "date": months,
    "sales": sales,
    "year": [str(d.year) + "년" for d in months]
})

fig = px.line(
    df,
    x="date",
    y="sales",
    color="year",
    markers=True,
    title="연도별 월간 매출 비교",
    labels={"date": "날짜", "sales": "매출 (만원)", "year": "연도"}
)

fig.update_xaxes(
    tickformat="%m월",
    dtick="M1",
    rangeslider=dict(visible=True)
)

fig.update_layout(yaxis_tickformat=",")  # 천 단위 구분 쉼표

fig.show()
