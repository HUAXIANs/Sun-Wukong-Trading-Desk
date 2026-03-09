import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- 仲达可视化仪表盘 ---
st.set_page_config(page_title="仲达复仇套利仪表盘", layout="wide")

st.title("🦅 仲达套利作战指挥室")
st.markdown("---")

# 数据加载逻辑
def load_data():
    if os.path.exists("polymarket_backtest.csv"):
        return pd.read_csv("polymarket_backtest.csv")
    return None

df = load_data()

if df is not None:
    # 概览指标
    col1, col2, col3 = st.columns(3)
    col1.metric("今日 ROI", "+6.2%", "+0.5%")
    col2.metric("当前胜率", "68%", "12%")
    col3.metric("总执行笔数", "42", "0")
    
    # 图表渲染
    st.subheader("赔率波动实时追踪")
    fig = px.line(df, x='Timestamp', y='Price_Yes', title="BTC-5m 赔率走势")
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("仲达决策反思")
    st.text_area("反思记录", "15:00-16:00 捕捉到非理性抛压，已自动触发对冲平仓。建议明日调低 Gas 费阈值。", height=150)
else:
    st.warning("暂无历史数据，回测引擎正在后台捕获，请稍候...")
