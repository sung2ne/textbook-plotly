from dash import Dash, html, dcc, callback, Output, Input, State
import plotly.express as px

app = Dash(__name__)

df = px.data.tips()

app.layout = html.Div([
    html.H1("다중 Input 콜백"),
    html.Div([
        html.Label("요일 선택"),
        dcc.Dropdown(
            id="day-dropdown",
            options=[{"label": d, "value": d} for d in ["Thur", "Fri", "Sat", "Sun"]],
            value="Sat",
            clearable=False,
            style={"width": "200px"}
        ),
    ], style={"marginBottom": "10px"}),
    html.Div([
        html.Label("식사 시간"),
        dcc.RadioItems(
            id="time-radio",
            options=[
                {"label": "점심", "value": "Lunch"},
                {"label": "저녁", "value": "Dinner"},
            ],
            value="Dinner",
            inline=True
        ),
    ], style={"marginBottom": "20px"}),
    dcc.Graph(id="tip-graph"),
    html.Hr(),
    html.H2("State 예제: 버튼 클릭 시에만 실행"),
    dcc.Input(id="search-input", type="text", placeholder="검색어 입력"),
    html.Button("검색", id="search-button", n_clicks=0),
    html.Div(id="search-result")
])

@callback(
    Output("tip-graph", "figure"),
    Input("day-dropdown", "value"),
    Input("time-radio", "value"),
)
def update_graph(selected_day, selected_time):
    filtered = df[(df["day"] == selected_day) & (df["time"] == selected_time)]
    if filtered.empty:
        fig = px.scatter(title=f"{selected_day} {selected_time}: 데이터 없음")
    else:
        fig = px.scatter(
            filtered,
            x="total_bill",
            y="tip",
            color="sex",
            size="size",
            title=f"{selected_day} {selected_time} — 식사 금액 vs 팁"
        )
    return fig

@callback(
    Output("search-result", "children"),
    Input("search-button", "n_clicks"),   # 버튼 클릭만 트리거
    State("search-input", "value"),       # 입력값은 상태로 읽기만
    prevent_initial_call=True             # 앱 시작 시 자동 실행 방지
)
def search(n_clicks, search_value):
    return f"검색어: {search_value} (클릭 횟수: {n_clicks})"

if __name__ == "__main__":
    app.run(debug=True)
