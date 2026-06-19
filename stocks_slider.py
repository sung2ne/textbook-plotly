import plotly.express as px
import pandas as pd

df = px.data.stocks()
df_long = df.melt(id_vars="date", var_name="company", value_name="price")

fig = px.line(
    df_long,
    x="date",
    y="price",
    color="company",
    title="기업별 주가 변화 (범위 슬라이더 포함)"
)

fig.update_xaxes(
    tickformat="%Y년 %m월",
    dtick="M3",
    rangeslider=dict(visible=True)
)

fig.show()
