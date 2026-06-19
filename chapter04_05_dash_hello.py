from dash import Dash, html, dcc
import plotly.express as px

app = Dash(__name__)

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species",
                 title="붓꽃 데이터 산점도")

app.layout = html.Div([
    html.H1("첫 Dash 앱"),
    html.P("Plotly 차트가 포함된 Dash 앱입니다."),
    dcc.Graph(figure=fig)   # Plotly Figure를 그대로 넣는다
])

if __name__ == "__main__":
    app.run(debug=True)
