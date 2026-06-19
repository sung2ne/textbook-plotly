import plotly.express as px

df = px.data.gapminder().query("year == 2007")

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    color="continent",
    hover_name="country",
    log_x=True,
    title="GDP vs 기대수명 → 산점도",
    labels={"gdpPercap": "1인당 GDP", "lifeExp": "기대수명", "continent": "대륙"}
)

fig.show()
