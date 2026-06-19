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
        text="붓꽃 종류별 꽃받침 크기",
        x=0.5,                # 0=왼쪽, 0.5=가운데, 1=오른쪽
        xanchor="center",
        font=dict(size=18)
    ),
    xaxis=dict(
        title="꽃받침 너비 (cm)",
        range=[1.5, 5.0],     # x축 범위 고정
        tickmode="linear",
        dtick=0.5             # 틱 간격
    ),
    yaxis=dict(
        title="꽃받침 길이 (cm)",
        range=[4.0, 8.5]
    )
)

fig.show()
