import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "month": list(range(1, 13)) * 2,
    "temp": [
        2.3, 4.1, 9.2, 15.3, 20.1, 24.6, 27.8, 28.2, 23.1, 16.4, 9.0, 3.5,
        5.8, 7.2, 11.3, 16.5, 21.0, 25.3, 28.5, 29.1, 24.2, 18.6, 12.4, 7.1
    ],
    "city": ["서울"] * 12 + ["부산"] * 12
})

fig = px.line(
    df,
    x="month",
    y="temp",
    color="city",
    line_dash="city",
    markers=True,
    title="서울 vs 부산 월별 평균 기온 (선 스타일 구분)"
)

fig.show()
