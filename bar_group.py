import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "quarter": ["Q1", "Q1", "Q1", "Q1",
                "Q2", "Q2", "Q2", "Q2",
                "Q3", "Q3", "Q3", "Q3",
                "Q4", "Q4", "Q4", "Q4"],
    "category": ["의류", "식품", "전자기기", "도서"] * 4,
    "sales": [
        3200, 4100, 5800, 1200,   # Q1
        2900, 4500, 6200, 1100,   # Q2
        4100, 3800, 5500, 1400,   # Q3
        5800, 4200, 7100, 1800    # Q4
    ]
})

fig = px.bar(
    df,
    x="quarter",
    y="sales",
    color="category",
    barmode="group",
    title="분기별 카테고리 매출 비교 (그룹)",
    labels={"quarter": "분기", "sales": "매출 (만원)", "category": "카테고리"}
)

fig.show()
