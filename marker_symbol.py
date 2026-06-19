import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    symbol="species"    # 종마다 다른 마커 모양
)

fig.update_traces(marker=dict(size=10))

fig.show()
