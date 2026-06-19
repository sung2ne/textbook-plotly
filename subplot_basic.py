from plotly.subplots import make_subplots
import plotly.graph_objects as go

# 2행 2열 격자 만들기
fig = make_subplots(rows=2, cols=2)

# 각 위치에 trace 추가
fig.add_trace(
    go.Scatter(x=[1, 2, 3], y=[4, 5, 6], name="선 그래프"),
    row=1, col=1
)

fig.add_trace(
    go.Bar(x=["A", "B", "C"], y=[10, 20, 15], name="막대 그래프"),
    row=1, col=2
)

fig.add_trace(
    go.Scatter(x=[1, 2, 3], y=[10, 8, 12], mode="markers", name="산점도"),
    row=2, col=1
)

fig.add_trace(
    go.Bar(x=["X", "Y", "Z"], y=[5, 15, 10], name="또 다른 막대"),
    row=2, col=2
)

fig.update_layout(title_text="2x2 서브플롯 기본 예시")
fig.show()
