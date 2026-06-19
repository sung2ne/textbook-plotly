import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

temp_data = {
    "연도": [2021] * 12 + [2022] * 12 + [2023] * 12,
    "월": list(range(1, 13)) * 3,
    "기온": [
        -2.5, 0.8, 6.2, 12.5, 18.3, 23.1,
        27.8, 28.2, 22.4, 15.1, 6.8, 0.2,
        -3.1, 1.2, 7.8, 13.2, 19.5, 23.8,
        28.5, 29.1, "N/A", 16.3, 7.2, 1.1,
        -1.8, 2.1, 8.3, 14.1, 19.8, 24.2,
        28.9, 29.5, 23.1, 15.8, 7.5, 1.3,
    ]
}

df_temp = pd.DataFrame(temp_data)
df_temp["기온"] = pd.to_numeric(df_temp["기온"], errors="coerce")
df_temp["기온"] = df_temp["기온"].interpolate(method="linear")
df_temp["연월"] = df_temp["연도"].astype(str) + "-" + df_temp["월"].astype(str).str.zfill(2)

pop_data = {
    "시도": ["서울", "부산", "대구", "인천", "광주", "대전", "울산",
            "세종", "경기", "강원", "충북", "충남", "전북", "전남",
            "경북", "경남", "제주"],
    "인구": [940, 333, 238, 300, 143, 145, 112,
            38, 1362, 153, 160, 212, 176, 182,
            258, 326, 68]
}

df_pop = pd.DataFrame(pop_data)
df_pop = df_pop.sort_values("인구", ascending=False)

pivot_temp = df_temp.pivot_table(
    values="기온",
    index="연도",
    columns="월"
)
month_labels = [f"{m}월" for m in range(1, 13)]

# 서브플롯으로 대시보드 구성 (2행 2열)
fig_dashboard = make_subplots(
    rows=2, cols=2,
    subplot_titles=[
        "월별 기온 추이 (연도별)",
        "시도별 인구",
        "기온 히트맵",
        ""
    ],
    specs=[
        [{"type": "scatter"}, {"type": "bar"}],
        [{"type": "heatmap"}, {"type": "table"}]
    ]
)

# (1,1) 선 그래프
for year in [2021, 2022, 2023]:
    subset = df_temp[df_temp["연도"] == year]
    fig_dashboard.add_trace(
        go.Scatter(
            x=subset["월"],
            y=subset["기온"],
            mode="lines+markers",
            name=str(year)
        ),
        row=1, col=1
    )

# (1,2) 막대 그래프 (상위 10개 시도)
top10 = df_pop.head(10)
fig_dashboard.add_trace(
    go.Bar(x=top10["시도"], y=top10["인구"], name="인구",
           marker_color="steelblue", showlegend=False),
    row=1, col=2
)

# (2,1) 히트맵
fig_dashboard.add_trace(
    go.Heatmap(
        z=pivot_temp.values,
        x=month_labels,
        y=pivot_temp.index.tolist(),
        colorscale="RdBu_r",
        showscale=False,
        text=pivot_temp.values.round(1),
        texttemplate="%{text}",
    ),
    row=2, col=1
)

# (2,2) 요약 테이블
summary = df_temp.groupby("연도")["기온"].agg(["min", "max", "mean"]).reset_index()
summary.columns = ["연도", "최저", "최고", "평균"]
fig_dashboard.add_trace(
    go.Table(
        header=dict(values=["연도", "최저(°C)", "최고(°C)", "평균(°C)"],
                   fill_color="steelblue", font_color="white"),
        cells=dict(values=[summary["연도"], summary["최저"].round(1),
                           summary["최고"].round(1), summary["평균"].round(1)])
    ),
    row=2, col=2
)

fig_dashboard.update_layout(
    title="공공데이터 분석 대시보드",
    height=700,
    showlegend=True
)
fig_dashboard.show()
