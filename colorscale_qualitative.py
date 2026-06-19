import plotly.express as px

df = px.data.gapminder().query("year == 2007")

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    color="continent",
    color_discrete_sequence=px.colors.qualitative.D3,
    title="범주형 컬러 스케일 (D3) - 대륙별 구분",
    log_x=True
)

fig.show()
