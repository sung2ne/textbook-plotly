import plotly.express as px
import numpy as np

# 성장률 데이터 (-30% ~ +30%)
growth_data = np.random.uniform(-30, 30, (6, 6))

fig = px.imshow(
    growth_data,
    color_continuous_scale="RdBu",
    color_continuous_midpoint=0,   # 중간값을 0으로
    title="발산형 컬러 스케일 (RdBu) - 성장률"
)

fig.show()
