from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px
import pandas as pd

# Bootstrap CSS (인터넷 연결 필요)
# 오프라인 환경에서는 pip install dash-bootstrap-components 후
# import dash_bootstrap_components as dbc
# external_stylesheets=[dbc.themes.BOOTSTRAP] 으로 대체할 수 있습니다.
external_stylesheets = [
    "https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css"
]

app = Dash(__name__, external_stylesheets=external_stylesheets)

# 데이터 준비
df = px.data.tips()
days = ["Thur", "Fri", "Sat", "Sun"]
sizes = sorted(df["size"].unique())

# ── 레이아웃 ─────────────────────────────────────────────
app.layout = html.Div([

    # 상단 제목 바
    html.Div([
        html.H1("캡스톤 분석 대시보드",
                className="text-white mb-0"),
        html.P("Tips Dataset — 요일·인원수별 식사 패턴 분석",
               className="text-white-50 mb-0")
    ], className="bg-dark p-4 mb-4"),

    # 본문: 좌측 필터 + 우측 그래프
    html.Div([

        # ── 좌측: 필터 패널 ──────────────────────────
        html.Div([
            html.Div([
                html.H5("필터", className="card-title"),

                html.Label("요일 선택", className="form-label mt-3"),
                dcc.Dropdown(
                    id="day-filter",
                    options=[{"label": d, "value": d} for d in days],
                    value=days,           # 전체 선택
                    multi=True,           # 복수 선택 허용
                    clearable=False,
                    placeholder="요일을 선택하세요"
                ),

                html.Label("최소 인원수", className="form-label mt-4"),
                dcc.Slider(
                    id="size-filter",
                    min=min(sizes),
                    max=max(sizes),
                    step=1,
                    value=min(sizes),
                    marks={s: str(s) for s in sizes},
                ),

                html.Label("성별", className="form-label mt-4"),
                dcc.Checklist(
                    id="sex-filter",
                    options=[
                        {"label": " 남성 (Male)", "value": "Male"},
                        {"label": " 여성 (Female)", "value": "Female"},
                    ],
                    value=["Male", "Female"],
                    inputStyle={"marginRight": "6px"},
                    labelStyle={"display": "block", "marginBottom": "4px"}
                ),

                html.Hr(),
                html.Div(id="summary-text", className="text-muted small")
            ], className="card-body")
        ], className="card shadow-sm",
           style={"width": "280px", "minWidth": "280px",
                  "marginRight": "20px", "alignSelf": "flex-start"}),

        # ── 우측: 그래프 영역 ──────────────────────────
        html.Div([
            dcc.Graph(id="scatter-graph"),
            dcc.Graph(id="bar-graph")
        ], style={"flex": "1"})

    ], style={"display": "flex", "padding": "0 20px 20px 20px"})

], style={"fontFamily": "Arial, sans-serif", "backgroundColor": "#f8f9fa",
          "minHeight": "100vh"})


# ── 콜백 ─────────────────────────────────────────────────
@callback(
    Output("scatter-graph", "figure"),
    Output("bar-graph", "figure"),
    Output("summary-text", "children"),
    Input("day-filter", "value"),
    Input("size-filter", "value"),
    Input("sex-filter", "value"),
)
def update_dashboard(selected_days, min_size, selected_sex):
    # 필터 적용
    if not selected_days:
        selected_days = days
    if not selected_sex:
        selected_sex = ["Male", "Female"]

    filtered = df[
        (df["day"].isin(selected_days)) &
        (df["size"] >= min_size) &
        (df["sex"].isin(selected_sex))
    ]

    # 산점도: 식사 금액 vs 팁
    fig_scatter = px.scatter(
        filtered,
        x="total_bill",
        y="tip",
        color="day",
        symbol="sex",
        size="size",
        hover_data=["time", "smoker"],
        category_orders={"day": days},
        title=f"식사 금액 vs 팁 (n={len(filtered)})",
        labels={"total_bill": "식사 금액 ($)", "tip": "팁 ($)"},
        template="plotly_white"
    )
    fig_scatter.update_layout(
        height=320,
        margin=dict(t=50, b=30, l=40, r=20)
    )

    # 막대 그래프: 요일별 평균 팁
    if filtered.empty:
        avg_tip = pd.DataFrame({"day": selected_days, "tip": [0] * len(selected_days)})
    else:
        avg_tip = (
            filtered.groupby("day")["tip"]
            .agg(["mean", "count"])
            .reset_index()
        )
        avg_tip.columns = ["day", "평균팁", "건수"]
        avg_tip = (
            pd.DataFrame({"day": days})
            .merge(avg_tip, on="day", how="left")
            .fillna(0)
        )

    fig_bar = px.bar(
        avg_tip,
        x="day",
        y="평균팁",
        color="day",
        text="평균팁",
        category_orders={"day": days},
        title="요일별 평균 팁",
        labels={"평균팁": "평균 팁 ($)"},
        template="plotly_white"
    )
    fig_bar.update_traces(
        texttemplate="%{text:.2f}",
        textposition="outside"
    )
    fig_bar.update_layout(
        height=320,
        showlegend=False,
        margin=dict(t=50, b=30, l=40, r=20)
    )

    # 요약 텍스트
    if filtered.empty:
        summary = "조건에 맞는 데이터가 없습니다."
    else:
        summary = [
            html.Strong("필터 결과"),
            html.Br(),
            f"총 {len(filtered)}건",
            html.Br(),
            f"평균 팁: ${filtered['tip'].mean():.2f}",
            html.Br(),
            f"평균 식사 금액: ${filtered['total_bill'].mean():.2f}",
        ]

    return fig_scatter, fig_bar, summary


if __name__ == "__main__":
    app.run(debug=True)
