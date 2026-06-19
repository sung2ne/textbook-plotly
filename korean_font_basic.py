import plotly.express as px
import platform

df = px.data.iris()

# OS에 맞는 한글 폰트 선택
system = platform.system()
if system == "Windows":
    korean_font = "Malgun Gothic"
elif system == "Darwin":    # macOS
    korean_font = "AppleGothic"
else:                       # Linux
    korean_font = "NanumGothic"

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    labels={
        "sepal_width": "꽃받침 너비 (cm)",
        "sepal_length": "꽃받침 길이 (cm)",
        "species": "종"
    },
    title="붓꽃 종류별 꽃받침 크기"
)

fig.update_layout(
    font=dict(family=korean_font, size=13)
)

fig.show()
