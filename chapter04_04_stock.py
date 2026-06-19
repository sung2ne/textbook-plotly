import yfinance as yf
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

samsung = yf.download("005930.KS", start="2023-01-01", end="2023-12-31")
samsung.columns = samsung.columns.droplevel(1) if isinstance(
    samsung.columns, pd.MultiIndex) else samsung.columns
samsung = samsung.reset_index()
samsung["MA5"] = samsung["Close"].rolling(window=5).mean()
samsung["MA20"] = samsung["Close"].rolling(window=20).mean()
samsung["MA60"] = samsung["Close"].rolling(window=60).mean()

fig_ma = go.Figure(
    data=[
        go.Candlestick(
            x=samsung["Date"],
            open=samsung["Open"],
            high=samsung["High"],
            low=samsung["Low"],
            close=samsung["Close"],
            increasing_line_color="red",
            decreasing_line_color="blue",
            name="캔들"
        )
    ]
)
fig_ma.add_trace(go.Scatter(
    x=samsung["Date"], y=samsung["MA5"],
    mode="lines", name="5일 이동평균",
    line=dict(color="orange", width=1)
))
fig_ma.add_trace(go.Scatter(
    x=samsung["Date"], y=samsung["MA20"],
    mode="lines", name="20일 이동평균",
    line=dict(color="purple", width=1.5)
))
fig_ma.add_trace(go.Scatter(
    x=samsung["Date"], y=samsung["MA60"],
    mode="lines", name="60일 이동평균",
    line=dict(color="green", width=2)
))
fig_ma.update_layout(
    title="삼성전자 캔들차트 + 이동평균선 (2023)",
    xaxis_title="날짜",
    yaxis_title="주가 (원)",
    xaxis_rangeslider_visible=False,
    legend=dict(orientation="h", y=1.02)
)
fig_ma.show()

# 범위 슬라이더와 범위 선택 버튼 추가
fig_slider = go.Figure(
    data=[
        go.Candlestick(
            x=samsung["Date"],
            open=samsung["Open"],
            high=samsung["High"],
            low=samsung["Low"],
            close=samsung["Close"],
            increasing_line_color="red",
            decreasing_line_color="blue",
            name="삼성전자"
        )
    ]
)
fig_slider.add_trace(go.Scatter(
    x=samsung["Date"], y=samsung["MA20"],
    mode="lines", name="20일선",
    line=dict(color="orange", width=1.5)
))

fig_slider.update_layout(
    title="삼성전자 (2023) - 범위 선택",
    xaxis=dict(
        rangeslider=dict(visible=True),   # 하단 슬라이더
        rangeselector=dict(               # 상단 버튼
            buttons=list([
                dict(count=1, label="1개월", step="month", stepmode="backward"),
                dict(count=3, label="3개월", step="month", stepmode="backward"),
                dict(count=6, label="6개월", step="month", stepmode="backward"),
                dict(step="all", label="전체")
            ])
        )
    ),
    yaxis_title="주가 (원)"
)
fig_slider.show()
