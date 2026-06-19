import plotly.express as px

df = px.data.iris()

# Colorblind 팔레트 사용
fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    color_discrete_sequence=px.colors.qualitative.Safe,
    title="색맹 친화적 팔레트 (Safe)"
)

fig.show()
