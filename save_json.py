import plotly.express as px
import json

df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")

# JSON 문자열로 변환
fig_json = fig.to_json()
print(type(fig_json))   # str

# 딕셔너리로 변환
fig_dict = fig.to_dict()
print(type(fig_dict))   # dict

# JSON 파일로 저장
with open("iris_scatter.json", "w", encoding="utf-8") as f:
    f.write(fig_json)

# JSON 파일에서 불러오기
import plotly.io as pio

with open("iris_scatter.json", "r", encoding="utf-8") as f:
    fig_loaded = pio.from_json(f.read())

fig_loaded.show()
