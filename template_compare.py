import plotly.express as px

x = ["1Q", "2Q", "3Q", "4Q"]
y = [120, 145, 132, 178]
templates = ["plotly", "plotly_white", "plotly_dark", "ggplot2"]

for template in templates:
    fig = px.bar(
        x=x, y=y,
        title=f"템플릿: {template}",
        template=template
    )
    fig.show()
