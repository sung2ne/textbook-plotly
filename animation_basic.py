import plotly.express as px

# gapminder 데이터: 국가별 GDP, 기대수명, 인구 시계열
df = px.data.gapminder()

fig = px.scatter(
    df,
    x="gdpPercap",
    y="lifeExp",
    animation_frame="year",        # 연도가 프레임
    animation_group="country",     # 국가가 그룹 (연결 추적)
    size="pop",                    # 인구가 버블 크기
    color="continent",             # 대륙이 색상
    hover_name="country",          # 마우스 오버시 국가명
    log_x=True,                    # X축 로그 스케일
    range_x=[100, 100000],         # X축 범위 고정
    range_y=[25, 90],              # Y축 범위 고정
    title="GDP vs 기대수명 변화 (1952~2007)"
)

fig.show()
