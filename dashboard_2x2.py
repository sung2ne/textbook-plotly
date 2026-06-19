from plotly.subplots import make_subplots
import plotly.graph_objects as go

# 샘플 데이터
quarters = ["1Q", "2Q", "3Q", "4Q"]
sales = [120, 145, 132, 178]

categories = ["기획", "개발", "디자인", "QA"]
contributions = [30, 40, 20, 10]

regions = ["서울", "경기", "인천", "부산", "대구"]
performance = [85, 72, 68, 91, 77]

items_x = [10, 20, 15, 30, 25, 18]
items_y = [22, 38, 29, 55, 47, 34]

# 2x2 서브플롯 생성
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "분기별 매출 추이",
        "팀별 기여도",
        "지역별 실적",
        "투입 vs 산출 상관관계"
    ),
    vertical_spacing=0.15,
    horizontal_spacing=0.1
)

# (1, 1) 선 그래프: 분기별 매출
fig.add_trace(
    go.Scatter(
        x=quarters,
        y=sales,
        mode="lines+markers",
        name="매출",
        line=dict(color="#1B3A5C", width=2),
        marker=dict(size=8)
    ),
    row=1, col=1
)

# (1, 2) 원형 차트: 팀별 기여도
fig.add_trace(
    go.Pie(
        labels=categories,
        values=contributions,
        name="기여도",
        hole=0.3
    ),
    row=1, col=2
)

# (2, 1) 막대 그래프: 지역별 실적
fig.add_trace(
    go.Bar(
        x=regions,
        y=performance,
        name="실적",
        marker_color="#4A90D9"
    ),
    row=2, col=1
)

# (2, 2) 산점도: 상관관계
fig.add_trace(
    go.Scatter(
        x=items_x,
        y=items_y,
        mode="markers",
        name="상관관계",
        marker=dict(size=10, color="#E67E22")
    ),
    row=2, col=2
)

fig.update_layout(
    title_text="캡스톤 프로젝트 중간발표 대시보드",
    height=700,
    showlegend=False
)

fig.show()
