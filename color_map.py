import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    color_discrete_map={
        "setosa": "#E74C3C",
        "versicolor": "#3498DB",
        "virginica": "#2ECC71"
    }
)

fig.show()
