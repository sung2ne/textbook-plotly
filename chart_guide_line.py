import plotly.express as px
import pandas as pd

df = px.data.stocks().melt(id_vars="date", var_name="company", value_name="price")

fig = px.line(
    df,
    x="date",
    y="price",
    color="company",
    title="주가 변화 → 선 그래프",
    labels={"date": "날짜", "price": "주가 (정규화)", "company": "기업"}
)

fig.show()
