import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    hover_name="species",
    hover_data=["petal_length", "petal_width"]
)

fig.show()
