import plotly.graph_objects as go
import plotly.express as px

df = px.data.iris()

fig = go.Figure()

for species in df["species"].unique():
    df_filtered = df[df["species"] == species]
    fig.add_trace(
        go.Scatter(
            x=df_filtered["sepal_width"],
            y=df_filtered["sepal_length"],
            mode="markers",
            name=species
        )
    )

fig.update_layout(title="붓꽃 산점도 (Graph Objects)")

fig.show()
