from plotly.subplots import make_subplots
import plotly.graph_objects as go

# 1행 2열: 왼쪽은 XY, 오른쪽은 도메인(파이)
fig = make_subplots(
    rows=1, cols=2,
    specs=[[{"type": "xy"}, {"type": "domain"}]],
    subplot_titles=("분기별 매출", "카테고리 비중")
)

# 왼쪽: 막대 그래프
fig.add_trace(
    go.Bar(
        x=["1Q", "2Q", "3Q", "4Q"],
        y=[120, 145, 132, 178],
        name="매출",
        marker_color="#1B3A5C"
    ),
    row=1, col=1
)

# 오른쪽: 원형 차트 (domain 타입)
fig.add_trace(
    go.Pie(
        labels=["국내", "해외", "온라인"],
        values=[55, 30, 15],
        name="비중"
    ),
    row=1, col=2
)

fig.update_layout(title_text="매출 현황 대시보드")
fig.show()
