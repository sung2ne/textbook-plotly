import plotly.express as px
import pprint

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

pprint.pprint(fig.to_dict())
