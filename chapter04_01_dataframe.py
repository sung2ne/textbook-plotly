import plotly.express as px
import pandas as pd

df = px.data.iris()

fig = px.scatter(
    df,
    x="sepal_width",
    y="sepal_length",
    color="species",
    size="petal_length",
    hover_data=["petal_width"],
    title="붓꽃 품종별 꽃받침 크기 분포"
)
fig.show()

wide_df = pd.DataFrame({
    "월": ["1월", "2월", "3월", "4월", "5월"],
    "서울": [2.5, 3.1, 7.2, 13.5, 18.9],
    "부산": [5.2, 5.8, 9.1, 14.3, 19.2],
    "대구": [4.8, 5.3, 8.7, 14.8, 20.1],
})

fig_wide = px.line(
    wide_df,
    x="월",
    y=["서울", "부산", "대구"],
    title="월별 평균 기온 (와이드폼)"
)
fig_wide.show()

long_df = pd.melt(
    wide_df,
    id_vars=["월"],
    var_name="도시",
    value_name="기온"
)

fig_long = px.line(
    long_df,
    x="월",
    y="기온",
    color="도시",
    markers=True,
    title="월별 평균 기온 (롱폼)"
)
fig_long.show()

# DataFrame.plot()으로 Plotly 차트 그리기
# pandas >= 1.0 + plotly 설치 필요
pd.options.plotting.backend = "plotly"

fig_plot = wide_df.set_index("월")[["서울", "부산", "대구"]].plot(
    title="월별 평균 기온 (df.plot 방식)"
)
fig_plot.show()

print("두 방식의 차이점:")
print("df.plot(backend='plotly') : 빠른 탐색, 코드 최소화")
print("px.line(df, ...) : 세밀한 제어, color/facet 등 추가 파라미터")
