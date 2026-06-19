import plotly.express as px
import pandas as pd
import numpy as np

df = px.data.tips()

grouped = df.groupby("day")["tip"].agg(["mean", "sum", "count"])
grouped = grouped.reset_index()
grouped.columns = ["day", "평균팁", "총팁", "건수"]
day_order = ["Thur", "Fri", "Sat", "Sun"]

fig = px.bar(
    grouped,
    x="day",
    y="평균팁",
    text="평균팁",
    category_orders={"day": day_order},
    color="평균팁",
    color_continuous_scale="Blues",
    title="요일별 평균 팁"
)
fig.update_traces(texttemplate="%{text:.2f}", textposition="outside")
fig.show()

pivot = df.pivot_table(
    values="tip",
    index="day",
    columns="sex",
    aggfunc="mean"
)
pivot = pivot.reindex(day_order)

fig2 = px.imshow(
    pivot,
    text_auto=".2f",
    color_continuous_scale="RdYlGn",
    title="요일 × 성별 평균 팁 히트맵"
)
fig2.update_layout(xaxis_title="성별", yaxis_title="요일")
fig2.show()

day_counts = df["day"].value_counts().reset_index()
day_counts.columns = ["day", "count"]

fig3 = px.pie(
    day_counts,
    names="day",
    values="count",
    hole=0.4,
    category_orders={"day": day_order},
    title="요일별 방문 비율"
)
fig3.update_traces(textposition="inside", textinfo="percent+label")
fig3.show()

# 시계열 데이터 생성 (2023년 1년치 가상 매출)
np.random.seed(42)
date_range = pd.date_range(start="2023-01-01", end="2023-12-31", freq="D")
sales_df = pd.DataFrame({
    "date": date_range,
    "sales": np.random.normal(loc=100, scale=20, size=len(date_range)).clip(50, 200)
})
sales_df = sales_df.set_index("date")

# 월별 집계 (resample) — named aggregation 사용
monthly = sales_df.resample("ME").agg(
    월평균=("sales", "mean"),
    월합계=("sales", "sum")
)
monthly = monthly.reset_index()
monthly["month"] = monthly["date"].dt.strftime("%Y-%m")

fig4 = px.line(
    monthly,
    x="month",
    y="월평균",
    markers=True,
    title="2023년 월별 평균 매출"
)
fig4.update_layout(xaxis_title="월", yaxis_title="평균 매출")
fig4.show()
