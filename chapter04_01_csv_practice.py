import plotly.express as px
import pandas as pd

# tips 데이터를 CSV로 저장 (실습용)
df_tips = px.data.tips()
df_tips.to_csv("tips.csv", index=False)

# CSV 파일 읽기
df = pd.read_csv("tips.csv")
print(df.dtypes)
print(df.shape)

# 성별·흡연 여부별 팁 분포
fig = px.scatter(
    df,
    x="total_bill",
    y="tip",
    color="sex",
    symbol="smoker",
    size="size",
    hover_data=["day", "time"],
    title="식사 금액과 팁의 관계"
)
fig.show()

# 요일별 평균 팁 막대 그래프
fig2 = px.bar(
    df,
    x="day",
    y="tip",
    color="sex",
    barmode="group",
    category_orders={"day": ["Thur", "Fri", "Sat", "Sun"]},
    title="요일별 팁 (성별 비교)"
)
fig2.show()
