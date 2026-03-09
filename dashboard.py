import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --- 仲达实时监控仪表盘 (纯净修复版) ---
st.set_page_config(page_title="仲达复仇指挥室", layout="wide")

st.title("🦅 仲达复仇指挥室 - 实时数据监控")
st.markdown("---")

# 数据读取函数 - 确保严谨性
@st.cache_data(ttl=60) # 每60秒自动刷新缓存
def get_live_data():
    if os.path.exists("polymarket_backtest.csv"):
        try:
            # 实时读取捕获的数据流
            data = pd.read_csv("polymarket_backtest.csv")
            if not data.empty:
                return data
        except Exception as e:
            st.error(f"数据解析异常: {e}")
    return None

df = get_live_data()

if df is not None:
    # 渲染真实数据
    st.subheader("当前盘面波动趋势")
    fig = px.line(df, x='Timestamp', y='Price_Yes', title="BTC 5m Volatility (Real-time)")
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("数据详情")
    st.dataframe(df.tail(10))
else:
    st.info("⚠️ 系统正处于监听模式：回测引擎正在后台捕获实时盘口数据，请等待第一笔数据写入CSV...")

st.sidebar.markdown("### 监控设置")
st.sidebar.success("数据总线已连接")
