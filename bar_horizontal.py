import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "category": ["의류", "식품", "전자기기", "도서"],
    "sales": [3200, 4100, 5800, 1200]
})

fig = px.bar(
    df,
    x="sales",
    y="category",
    orientation="h",
    title="카테고리별 매출 (수평)",
    labels={"category": "카테고리", "sales": "매출 (만원)"}
)

fig.show()
