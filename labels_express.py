import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 종류별 꽃받침 크기",
    labels={
        "sepal_width": "꽃받침 너비 (cm)",
        "sepal_length": "꽃받침 길이 (cm)",
        "species": "종"
    }
)

fig.show()
