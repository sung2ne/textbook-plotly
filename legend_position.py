import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 종류별 꽃받침 크기"
)

fig.update_layout(
    legend=dict(
        x=0.01,           # 0=차트 왼쪽 끝, 1=차트 오른쪽 끝
        y=0.99,           # 0=차트 아래 끝, 1=차트 위 끝
        xanchor="left",
        yanchor="top",
        bgcolor="rgba(255, 255, 255, 0.8)",   # 반투명 흰색 배경
        bordercolor="lightgray",
        borderwidth=1
    )
)

fig.show()
