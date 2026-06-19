import chart_studio
import chart_studio.plotly as py
import plotly.express as px

chart_studio.tools.set_credentials_file(
    username="your_username",
    api_key="your_api_key"
)

fig = px.scatter(x=[1, 2, 3], y=[4, 5, 6], title="Chart Studio 예시")
py.plot(fig, filename="my-scatter", auto_open=True)
