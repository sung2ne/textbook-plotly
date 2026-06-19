import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "month": list(range(1, 13)),
    "temp": [2.3, 4.1, 9.2, 15.3, 20.1, 24.6, 27.8, 28.2, 23.1, 16.4, 9.0, 3.5]
})

fig = px.line(
    df,
    x="month",
    y="temp",
    title="월별 평균 기온",
    markers=True
)

fig.show()
