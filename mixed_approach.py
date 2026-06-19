import plotly.express as px

df = px.data.iris()

# Express로 기본 차트 만들기
fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

# Graph Objects 메서드로 수정하기
fig.add_hline(y=6.0, line_dash="dash", line_color="red", annotation_text="기준선")

fig.show()
