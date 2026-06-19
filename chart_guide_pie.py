import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "label": ["의류", "식품", "전자기기", "도서", "스포츠"],
    "value": [3200, 4100, 5800, 1200, 2700]
})

fig = px.pie(
    df,
    values="value",
    names="label",
    hole=0.35,
    title="카테고리별 매출 비율 → 도넛 차트"
)

fig.update_traces(textinfo="label+percent")

fig.show()
