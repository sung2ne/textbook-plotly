import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

print(f"트레이스 개수: {len(fig.data)}")
print(f"첫 번째 트레이스 타입: {type(fig.data[0])}")
print(f"첫 번째 트레이스 이름: {fig.data[0].name}")
