import plotly.express as px

df = px.data.gapminder()

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    animation_frame="year",
    animation_group="country",
    size="pop",
    color="continent",
    hover_name="country",
    log_x=True,
    range_x=[200, 120000],
    range_y=[25, 90],
    title="GDP vs 기대수명 애니메이션"
)

# HTML 저장
fig.write_html("gapminder_animation.html")
print("저장 완료: gapminder_animation.html")
