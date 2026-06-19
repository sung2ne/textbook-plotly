import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    color_discrete_sequence=["#E74C3C", "#3498DB", "#2ECC71"]
)

fig.show()
