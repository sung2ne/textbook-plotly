import plotly.express as px
import pandas as pd

months = ["1월", "2월", "3월", "4월", "5월", "6월",
          "7월", "8월", "9월", "10월", "11월", "12월"]

df = pd.DataFrame({
    "month": months * 2,
    "temp": [
        2.3, 4.1, 9.2, 15.3, 20.1, 24.6, 27.8, 28.2, 23.1, 16.4, 9.0, 3.5,
        5.8, 7.2, 11.3, 16.5, 21.0, 25.3, 28.5, 29.1, 24.2, 18.6, 12.4, 7.1
    ],
    "city": ["서울"] * 12 + ["부산"] * 12
})

# month 컬럼을 카테고리로 지정해 순서 유지
df["month"] = pd.Categorical(df["month"], categories=months, ordered=True)
df = df.sort_values("month")

fig = px.line(
    df,
    x="month",
    y="temp",
    color="city",
    markers=True,
    title="2024년 서울·부산 월별 평균 기온",
    labels={"month": "월", "temp": "기온 (°C)", "city": "도시"}
)

fig.update_layout(
    xaxis_title="월",
    yaxis_title="기온 (°C)",
    legend_title="도시"
)

fig.show()
