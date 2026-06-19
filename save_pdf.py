import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go

# 발표 자료용 대시보드 (고해상도)
fig = make_subplots(
    rows=1, cols=2,
    subplot_titles=("분기별 매출", "대륙별 기대수명")
)

fig.add_trace(
    go.Bar(
        x=["1Q", "2Q", "3Q", "4Q"],
        y=[120, 145, 132, 178],
        marker_color="#1B3A5C"
    ),
    row=1, col=1
)

df = px.data.gapminder().query("year == 2007")
continent_avg = df.groupby("continent")["lifeExp"].mean().reset_index()

fig.add_trace(
    go.Bar(
        x=continent_avg["continent"],
        y=continent_avg["lifeExp"],
        marker_color="#4A90D9"
    ),
    row=1, col=2
)

fig.update_layout(
    title_text="캡스톤 프로젝트 발표 자료",
    showlegend=False,
    height=500
)

# PDF 저장 (A4 가로 비율)
fig.write_image(
    "capstone_dashboard.pdf",
    width=1123,    # A4 가로 (96 DPI 기준)
    height=794     # A4 세로
)

print("PDF 저장 완료: capstone_dashboard.pdf")
