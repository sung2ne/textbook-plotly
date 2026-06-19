import plotly.express as px

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 데이터 산점도"
)

# PNG 저장 (기본)
fig.write_image("iris_scatter.png")

# 고해상도 PNG (발표용)
fig.write_image(
    "iris_scatter_hd.png",
    width=1920,
    height=1080,
    scale=2          # 2배 해상도 (Retina 디스플레이용)
)

# SVG 저장 (무손실, 벡터)
fig.write_image("iris_scatter.svg")

# JPEG 저장 (파일 크기 작음)
fig.write_image("iris_scatter.jpg")
