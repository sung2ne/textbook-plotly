import plotly.express as px

df = px.data.gapminder().query("year == 2007")

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    color="continent",
    hover_name="country",
    trendline="ols",
    title="2007년 국가별 GDP vs 기대수명 (추세선 포함)",
    labels={
        "gdpPercap": "1인당 GDP (USD)",
        "lifeExp": "기대수명 (세)",
        "continent": "대륙"
    }
)

fig.show()
