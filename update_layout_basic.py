import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species"
)

fig.update_layout(
    title=dict(
        text="붓꽃 산점도",
        font=dict(size=20, color="darkblue")
    ),
    xaxis_title="꽃받침 너비 (cm)",
    yaxis_title="꽃받침 길이 (cm)",
    width=800,
    height=500
)

fig.show()
