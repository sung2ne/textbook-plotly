import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "quarter": ["Q1", "Q1", "Q1", "Q1",
                "Q2", "Q2", "Q2", "Q2",
                "Q3", "Q3", "Q3", "Q3",
                "Q4", "Q4", "Q4", "Q4"],
    "category": ["의류", "식품", "전자기기", "도서"] * 4,
    "sales": [
        3200, 4100, 5800, 1200,
        2900, 4500, 6200, 1100,
        4100, 3800, 5500, 1400,
        5800, 4200, 7100, 1800
    ]
})

fig = px.bar(
    df,
    x="quarter",
    y="sales",
    color="category",
    barmode="stack",
    title="분기별 카테고리 매출 비율",
    labels={"quarter": "분기", "sales": "비율 (%)", "category": "카테고리"}
)
fig.update_layout(barnorm="percent")

fig.show()
