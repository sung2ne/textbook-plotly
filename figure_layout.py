import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 산점도"
)

print(fig.layout.title.text)    # "붓꽃 산점도"
print(fig.layout.xaxis.title)   # 축 제목 객체
