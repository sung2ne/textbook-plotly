from plotly_resampler import FigureResampler
import plotly.graph_objects as go
import numpy as np

N = 1_000_000  # 백만 개 데이터
t = np.linspace(0, 100, N)
y = np.sin(t) + np.random.randn(N) * 0.1

fig = FigureResampler(go.Figure())
fig.add_trace(go.Scatter(name="시계열"), hf_x=t, hf_y=y)
fig.show_dash(mode="inline")
