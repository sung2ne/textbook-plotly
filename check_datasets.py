import plotly.express as px

# iris 데이터셋
df_iris = px.data.iris()
print(df_iris.head())
print(df_iris.columns.tolist())

# gapminder 데이터셋
df_gap = px.data.gapminder()
print(df_gap.head())
print(df_gap.columns.tolist())
