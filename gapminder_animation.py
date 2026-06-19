import plotly.express as px
import plotly.io as pio

# 학교 템플릿이 이미 등록되어 있다면 아래 줄 활성화
# pio.templates.default = "school"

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
    hover_data={"pop": ":,", "gdpPercap": ":,.0f"},
    log_x=True,
    size_max=55,
    range_x=[200, 120000],
    range_y=[25, 90],
    color_discrete_sequence=px.colors.qualitative.D3,
    labels={
        "gdpPercap": "1인당 GDP (달러, 로그 스케일)",
        "lifeExp": "기대수명 (세)",
        "pop": "인구",
        "continent": "대륙"
    },
    title="전 세계 GDP와 기대수명의 변화 (1952~2007)"
)

fig.update_layout(
    height=600,
    title_font_size=18
)

fig.show()
