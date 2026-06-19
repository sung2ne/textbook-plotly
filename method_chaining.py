import plotly.express as px

df = px.data.iris()

fig = (
    px.scatter(df, x="sepal_width", y="sepal_length", color="species")
    .update_layout(
        title="붓꽃 산점도",
        xaxis_title="꽃받침 너비 (cm)",
        yaxis_title="꽃받침 길이 (cm)"
    )
    .update_traces(
        marker=dict(size=8, opacity=0.7)
    )
)

fig.show()
