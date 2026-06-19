import plotly.io as pio
import platform

def setup_plotly_korean():
    """Plotly 한글 폰트 전역 설정."""
    system = platform.system()
    if system == "Windows":
        font = "Malgun Gothic"
    elif system == "Darwin":
        font = "AppleGothic"
    else:
        font = "NanumGothic"

    pio.templates["plotly"].layout.font = dict(family=font, size=13)
    pio.templates.default = "plotly"
    return font


# 사용 예시
if __name__ == "__main__":
    import plotly.express as px

    setup_plotly_korean()

    df = px.data.tips()
    fig = px.box(
        df,
        x="day",
        y="total_bill",
        color="sex",
        title="요일별 식사 금액"
    )
    fig.show()
