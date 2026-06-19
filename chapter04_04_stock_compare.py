import yfinance as yf
import plotly.graph_objects as go
import pandas as pd
from plotly.subplots import make_subplots

# 데이터 수집
samsung = yf.download("005930.KS", start="2023-01-01", end="2023-12-31")
apple = yf.download("AAPL", start="2023-01-01", end="2023-12-31")

# MultiIndex 처리 (yfinance가 MultiIndex 컬럼을 반환하는 경우)
if isinstance(samsung.columns, pd.MultiIndex):
    samsung.columns = samsung.columns.droplevel(1)
if isinstance(apple.columns, pd.MultiIndex):
    apple.columns = apple.columns.droplevel(1)

samsung = samsung.reset_index()
apple = apple.reset_index()

# 이동평균 계산
samsung["MA20"] = samsung["Close"].rolling(20).mean()
apple["MA20"] = apple["Close"].rolling(20).mean()

# 이중 Y축 서브플롯
fig = make_subplots(
    rows=2, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.05,
    subplot_titles=["삼성전자 vs 애플 종가 비교", "거래량"],
    specs=[[{"secondary_y": True}], [{"secondary_y": False}]]
)

# 삼성전자 종가 (왼쪽 Y축)
fig.add_trace(
    go.Scatter(x=samsung["Date"], y=samsung["Close"],
               name="삼성전자", line=dict(color="royalblue")),
    row=1, col=1, secondary_y=False
)
fig.add_trace(
    go.Scatter(x=samsung["Date"], y=samsung["MA20"],
               name="삼성 20일선", line=dict(color="royalblue", dash="dot", width=1)),
    row=1, col=1, secondary_y=False
)

# 애플 종가 (오른쪽 Y축)
fig.add_trace(
    go.Scatter(x=apple["Date"], y=apple["Close"],
               name="애플", line=dict(color="tomato")),
    row=1, col=1, secondary_y=True
)
fig.add_trace(
    go.Scatter(x=apple["Date"], y=apple["MA20"],
               name="애플 20일선", line=dict(color="tomato", dash="dot", width=1)),
    row=1, col=1, secondary_y=True
)

# 거래량 막대
fig.add_trace(
    go.Bar(x=samsung["Date"], y=samsung["Volume"],
           name="삼성 거래량", marker_color="steelblue", opacity=0.5),
    row=2, col=1
)

fig.update_yaxes(title_text="삼성전자 (원)", secondary_y=False, row=1, col=1)
fig.update_yaxes(title_text="애플 (USD)", secondary_y=True, row=1, col=1)
fig.update_yaxes(title_text="거래량", row=2, col=1)
fig.update_layout(
    title="삼성전자 vs 애플 주가 비교 대시보드 (2023)",
    height=600,
    legend=dict(orientation="h", y=1.05)
)
fig.show()
