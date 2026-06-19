import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 학교 템플릿 등록 (custom_template.py에서 정의한 것)
# pio.templates.default = "school"

quarters = ["1Q", "2Q", "3Q", "4Q"]
sales = [120, 145, 132, 178]
growth = [None, 20.8, -8.9, 34.8]

# 최종 발표용 차트
fig = make_subplots(
    specs=[[{"secondary_y": True}]],
    subplot_titles=["분기별 매출 및 성장률"]
)

fig.add_trace(
    go.Bar(
        x=quarters,
        y=sales,
        name="매출 (억원)",
        marker_color="#1B3A5C"
    ),
    secondary_y=False
)

fig.add_trace(
    go.Scatter(
        x=quarters,
        y=growth,
        name="성장률 (%)",
        mode="lines+markers",
        line=dict(color="#E74C3C", width=3),
        marker=dict(size=10)
    ),
    secondary_y=True
)

fig.update_yaxes(title_text="매출 (억원)", secondary_y=False)
fig.update_yaxes(title_text="성장률 (%)", secondary_y=True)
fig.update_layout(
    title_text="2024년 캡스톤 프로젝트 성과 분석",
    height=500
)

# 인터랙티브 HTML (발표 중 직접 조작)
fig.write_html(
    "presentation_main.html",
    include_plotlyjs=True
)

# 고해상도 PNG (슬라이드 삽입용)
fig.write_image(
    "presentation_main.png",
    width=1920,
    height=1080,
    scale=2
)

# PDF (교수님 제출용)
fig.write_image(
    "presentation_main.pdf",
    width=1123,
    height=794
)

print("발표 자료 저장 완료.")
print("  - presentation_main.html (인터랙티브)")
print("  - presentation_main.png (슬라이드 삽입용)")
print("  - presentation_main.pdf (제출용)")
