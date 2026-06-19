import plotly.express as px
import pandas as pd

df = pd.DataFrame({
    "topic": ["AI 추천 시스템", "스마트 팜", "헬스케어 앱", "교통 최적화", "환경 모니터링"],
    "count": [38, 25, 22, 19, 16]
})

fig = px.pie(
    df,
    values="count",
    names="topic",
    title="캡스톤 프로젝트 주제 선호도 (1위 강조)"
)

fig.update_traces(
    textinfo="label+percent",
    pull=[0.1, 0, 0, 0, 0]  # 첫 번째 조각(AI 추천 시스템)만 분리
)

fig.show()
