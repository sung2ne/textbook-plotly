import plotly.express as px

df = px.data.iris()

# plotly_white 템플릿 적용
fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 데이터 산점도 (plotly_white)",
    template="plotly_white"
)

fig.show()
