import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

fig.update_traces(
    marker=dict(
        size=10,
        opacity=0.8,
        line=dict(width=1.5, color="white")
    )
)

fig.show()
