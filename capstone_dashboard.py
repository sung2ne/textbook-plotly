from plotly.subplots import make_subplots
import plotly.graph_objects as go

quarters = ["1Q", "2Q", "3Q", "4Q"]
sales = [120, 145, 132, 178]
growth = [None, 20.8, -8.9, 34.8]

categories = ["국내 영업", "해외 수출", "온라인 판매"]
shares = [55, 30, 15]

# 위쪽: 이중 Y축 (2칸 차지), 아래쪽: 원형 차트
fig = make_subplots(
    rows=2, cols=2,
    specs=[
        [{"secondary_y": True, "colspan": 2}, None],
        [{"type": "domain"}, {"type": "xy"}]
    ],
    subplot_titles=(
        "분기별 매출 및 성장률",
        "",
        "판매 채널 비중",
        "지역별 실적"
    ),
    row_heights=[0.6, 0.4],
    vertical_spacing=0.2
)

# 위: 매출 막대
fig.add_trace(
    go.Bar(
        x=quarters,
        y=sales,
        name="매출 (억원)",
        marker_color="#1B3A5C"
    ),
    row=1, col=1,
    secondary_y=False
)

# 위: 성장률 선
fig.add_trace(
    go.Scatter(
        x=quarters,
        y=growth,
        name="성장률 (%)",
        mode="lines+markers",
        line=dict(color="#E74C3C", width=2),
        marker=dict(size=9)
    ),
    row=1, col=1,
    secondary_y=True
)

# 아래 왼쪽: 원형
fig.add_trace(
    go.Pie(
        labels=categories,
        values=shares,
        hole=0.4,
        name="채널"
    ),
    row=2, col=1
)

# 아래 오른쪽: 막대
fig.add_trace(
    go.Bar(
        x=["서울", "경기", "인천", "부산"],
        y=[85, 72, 68, 91],
        name="지역 실적",
        marker_color="#4A90D9"
    ),
    row=2, col=2
)

fig.update_yaxes(title_text="매출 (억원)", secondary_y=False, row=1, col=1)
fig.update_yaxes(title_text="성장률 (%)", secondary_y=True, row=1, col=1)

fig.update_layout(
    title_text="캡스톤 프로젝트 최종 발표 대시보드",
    height=700,
    showlegend=True
)

fig.show()
