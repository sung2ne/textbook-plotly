import plotly.express as px

df = px.data.stocks()
print(df.head())
print(df.dtypes)
