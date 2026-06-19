import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월", "6월"],
    "기온": [2.1, 4.3, 9.8, 15.6, 20.2, 24.7],
    "강수량": [21, 35, 45, 75, 93, 108]
})

# 선 차트 한 줄
fig = px.line(df, x="월", y="기온", title="월별 기온")
fig.show()
