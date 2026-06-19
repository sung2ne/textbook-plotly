from plotly.subplots import make_subplots
import plotly.graph_objects as go

# secondary_y 활성화
fig = make_subplots(
    specs=[[{"secondary_y": True}]]
)

# 첫 번째 Y축: 매출 (막대 그래프)
fig.add_trace(
    go.Bar(
        x=["1Q", "2Q", "3Q", "4Q"],
        y=[120, 145, 132, 178],
        name="매출 (억원)",
        marker_color="#1B3A5C"
    ),
    secondary_y=False
)

# 두 번째 Y축: 성장률 (선 그래프)
fig.add_trace(
    go.Scatter(
        x=["1Q", "2Q", "3Q", "4Q"],
        y=[None, 20.8, -8.9, 34.8],
        name="성장률 (%)",
        mode="lines+markers",
        line=dict(color="#E74C3C", width=2),
        marker=dict(size=8)
    ),
    secondary_y=True
)

# 축 레이블
fig.update_yaxes(title_text="매출 (억원)", secondary_y=False)
fig.update_yaxes(title_text="성장률 (%)", secondary_y=True)

fig.update_layout(
    title_text="분기별 매출과 성장률",
    xaxis_title="분기"
)

fig.show()
