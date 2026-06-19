import plotly.express as px
import plotly.io as pio
import platform

# OS 감지 후 폰트 설정
system = platform.system()
if system == "Windows":
    korean_font = "Malgun Gothic"
elif system == "Darwin":
    korean_font = "AppleGothic"
else:
    korean_font = "NanumGothic"

# 전역 폰트 설정
pio.templates["plotly"].layout.font = dict(family=korean_font, size=13)
pio.templates.default = "plotly"

# 이후의 모든 차트에 자동 적용
df = px.data.iris()

fig1 = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    title="붓꽃 산점도"
)
fig1.show()

fig2 = px.histogram(
    df,
    x="sepal_length",
    color="species",
    title="꽃받침 길이 분포"
)
fig2.show()
