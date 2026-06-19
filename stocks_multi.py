import plotly.express as px
import pandas as pd

df = px.data.stocks()

# wide → long 변환
df_long = df.melt(
    id_vars="date",
    var_name="company",
    value_name="price"
)

fig = px.line(
    df_long,
    x="date",
    y="price",
    color="company",
    title="기업별 주가 변화 (2018 기준 정규화)",
    labels={"date": "날짜", "price": "주가 (정규화)", "company": "기업"}
)

fig.show()
