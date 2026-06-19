import plotly.express as px
import numpy as np

# 상관관계 행렬 (히트맵 예시)
np.random.seed(42)
data = np.random.rand(8, 8)

fig = px.imshow(
    data,
    color_continuous_scale="Viridis",   # 순차형
    title="순차형 컬러 스케일 (Viridis)"
)

fig.show()
