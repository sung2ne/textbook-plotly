import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

fig.update_layout(legend_title_text="붓꽃 종류")

fig.show()
