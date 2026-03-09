import requests
import time
import json

# 目标盘面：BTC 5分钟波动盘
# Condition ID 通常位于 URL 路径中，或者可以通过 event ID 获取
# 这里直接使用 event ID 或 slug 进行探测
URL = "https://gamma-api.polymarket.com/events/btc-updown-5m-1773048300"

def monitor_crypto_volatility():
    """
    监控 BTC 5分钟高频波动盘
    """
    print(f"--- 仲达正在深层监控: BTC 5m Volatility ---")
    try:
        response = requests.get(URL)
        data = response.json()
        
        # 提取市场状态
        markets = data.get('markets', [])
        for m in markets:
            question = m.get('question')
            price = m.get('price') # 当前概率/赔率
            print(f"标的: {question}")
            print(f"当前价格 (赔率): {price}")
            
            # 计算简单的波动信号
            if price:
                p = float(price)
                if p > 0.6 or p < 0.4:
                    print("⚠️ 信号强度增强：市场出现显著偏移，进入套利观察期！")
        
    except Exception as e:
        print(f"监控异常: {e}")

if __name__ == "__main__":
    monitor_crypto_volatility()
