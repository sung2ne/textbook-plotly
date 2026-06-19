import plotly.express as px
import numpy as np
import pandas as pd

np.random.seed(42)
scores = np.random.normal(loc=72, scale=12, size=200).clip(0, 100)
df = pd.DataFrame({"score": scores})

fig = px.histogram(
    df,
    x="score",
    nbins=20,
    marginal="box",
    title="중간고사 점수 분포 (박스플롯 주변 분포 포함)",
    labels={"score": "점수"}
)

fig.show()
