import plotly.io as pio
import plotly.graph_objects as go

# school 템플릿은 앞의 코드에서 이미 등록되어 있음

# simple_white를 베이스로, school 설정을 추가로 적용
fig = go.Figure(
    data=[
        go.Bar(x=["A", "B", "C"], y=[10, 20, 15])
    ],
    layout=go.Layout(
        title_text="조합 템플릿 예시",
        template="simple_white+school"
    )
)

fig.show()
