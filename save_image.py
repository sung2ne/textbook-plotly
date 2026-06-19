import plotly.express as px

fig = px.line(x=[1, 2, 3], y=[1, 4, 9], title="저장 테스트")
fig.write_image("chart.png")   # PNG 저장
fig.write_image("chart.svg")   # SVG 저장
fig.write_html("chart.html")   # HTML 저장 (kaleido 불필요)
