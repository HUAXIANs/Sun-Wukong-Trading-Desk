import requests
import numpy as np

# 使用测试 Market ID
market_id = "75467129615908319583031474642658885479135630431889036121812713428992454630178"
url = f"https://clob.polymarket.com/order-book/{market_id}"
data = requests.get(url).json()

bids = [float(b['price']) for b in data.get('bids', [])]
asks = [float(a['price']) for a in data.get('asks', [])]

if bids and asks:
    spread = asks[0] - bids[0]
    print(f"--- 实时深度分析 ---")
    print(f"Bid: {bids[0]}, Ask: {asks[0]}")
    print(f"Spread: {spread:.4f}")
    print(f"状态: {'【建议执行】' if spread > 0.02 else '【保持观望】'}")
else:
    print("未获取到足够深度")