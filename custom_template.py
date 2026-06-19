import plotly.io as pio
import plotly.graph_objects as go
import plotly.express as px

# 학교 브랜드 색상 팔레트
BRAND_COLORS = [
    "#1B3A5C",   # 남색 (메인)
    "#4A90D9",   # 밝은 파란색
    "#7FB3E0",   # 연한 파란색
    "#E67E22",   # 주황색 (강조)
    "#2ECC71",   # 초록색
    "#E74C3C",   # 빨간색
    "#9B59B6",   # 보라색
    "#F39C12",   # 노란색
]

# 커스텀 템플릿 정의
school_template = go.layout.Template(
    layout=go.Layout(
        # 색상 팔레트
        colorway=BRAND_COLORS,

        # 배경
        paper_bgcolor="white",
        plot_bgcolor="white",

        # 폰트
        font=dict(
            family="Malgun Gothic, AppleGothic, sans-serif",
            size=13,
            color="#2C3E50"
        ),

        # 제목 스타일
        title=dict(
            font=dict(
                size=18,
                color="#1B3A5C",
                family="Malgun Gothic, AppleGothic, sans-serif"
            ),
            x=0.05
        ),

        # X축 기본 스타일
        xaxis=dict(
            showgrid=True,
            gridcolor="#ECF0F1",
            gridwidth=1,
            linecolor="#BDC3C7",
            linewidth=1,
            showline=True,
            zeroline=False
        ),

        # Y축 기본 스타일
        yaxis=dict(
            showgrid=True,
            gridcolor="#ECF0F1",
            gridwidth=1,
            linecolor="#BDC3C7",
            linewidth=1,
            showline=True,
            zeroline=False
        ),

        # 범례 스타일
        legend=dict(
            bgcolor="rgba(255,255,255,0.8)",
            bordercolor="#BDC3C7",
            borderwidth=1
        )
    )
)

# 템플릿 등록
pio.templates["school"] = school_template

# 전역 기본값으로 설정
pio.templates.default = "school"

# 이제 모든 차트에 school 템플릿이 적용됨
quarters = ["1Q", "2Q", "3Q", "4Q"]
sales_a = [120, 145, 132, 178]
sales_b = [95, 110, 125, 140]
sales_c = [80, 88, 102, 115]

fig = go.Figure()

fig.add_trace(go.Bar(x=quarters, y=sales_a, name="팀 A"))
fig.add_trace(go.Bar(x=quarters, y=sales_b, name="팀 B"))
fig.add_trace(go.Bar(x=quarters, y=sales_c, name="팀 C"))

fig.update_layout(
    title_text="분기별 팀 실적 비교",
    barmode="group",
    xaxis_title="분기",
    yaxis_title="실적 (억원)"
)

fig.show()
