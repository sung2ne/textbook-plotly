from dash import Dash, html, dcc, callback, Output, Input
import plotly.express as px

app = Dash(__name__)
df = px.data.tips()

CHART_TYPES = {
    "scatter": "산점도",
    "bar": "막대 그래프",
    "box": "박스 플롯",
    "violin": "바이올린 플롯",
    "histogram": "히스토그램"
}

app.layout = html.Div([
    html.H1("차트 타입 선택기"),
    dcc.Dropdown(
        id="chart-type",
        options=[{"label": v, "value": k} for k, v in CHART_TYPES.items()],
        value="scatter",
        clearable=False,
        style={"width": "300px", "marginBottom": "20px"}
    ),
    dcc.Graph(id="output-graph")
], style={"padding": "20px"})

@callback(
    Output("output-graph", "figure"),
    Input("chart-type", "value")
)
def update_chart(chart_type):
    if chart_type == "scatter":
        return px.scatter(df, x="total_bill", y="tip", color="day",
                          title="산점도: 식사 금액 vs 팁")
    elif chart_type == "bar":
        avg = df.groupby("day")["tip"].mean().reset_index()
        return px.bar(avg, x="day", y="tip",
                      category_orders={"day": ["Thur", "Fri", "Sat", "Sun"]},
                      title="막대 그래프: 요일별 평균 팁")
    elif chart_type == "box":
        return px.box(df, x="day", y="tip", color="sex",
                      category_orders={"day": ["Thur", "Fri", "Sat", "Sun"]},
                      title="박스 플롯: 요일별 팁 분포")
    elif chart_type == "violin":
        return px.violin(df, x="day", y="tip", color="sex", box=True,
                         category_orders={"day": ["Thur", "Fri", "Sat", "Sun"]},
                         title="바이올린 플롯: 요일별 팁 분포")
    else:
        return px.histogram(df, x="tip", nbins=30, title="히스토그램: 팁 분포")

if __name__ == "__main__":
    app.run(debug=True)
