import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="petal_length",             # 연속형 변수
    color_continuous_scale="Viridis"  # 색상 스케일
)

fig.show()
