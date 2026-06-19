import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    hover_name="species",
    hover_data={
        "petal_length": ":.2f",   # 소수점 2자리
        "petal_width": True,      # 기본 포맷으로 표시
        "sepal_width": False      # 숨김 (x축 값이라 중복 방지)
    }
)

fig.show()
