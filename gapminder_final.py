import plotly.express as px

df = px.data.gapminder().query("year == 2007")

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    color="continent",
    size="pop",
    size_max=55,
    hover_name="country",
    log_x=True,       # x축 로그 스케일
    title="2007년 국가별 GDP vs 기대수명",
    labels={
        "gdpPercap": "1인당 GDP (USD, 로그 스케일)",
        "lifeExp": "기대수명 (세)",
        "continent": "대륙",
        "pop": "인구"
    }
)

fig.update_layout(
    xaxis_title="1인당 GDP (USD, 로그 스케일)",
    yaxis_title="기대수명 (세)"
)

fig.show()
