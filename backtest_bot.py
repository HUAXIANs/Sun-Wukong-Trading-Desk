import time
import requests
import numpy as np

# 市场 IDs (以之前的 GTA VI 关联市场为例)
MARKET_IDS = [
    "75467129615908319583031474642658885479135630431889036121812713428992454630178",
    "8501497159083948713316135768103773293754490207922884688769443031624417212426"
]

def simulate_backtest(market_id):
    """
    模拟 24 小时回测：
    每分钟抓取一次订单簿数据，计算 Bid-Ask Spread 带来的套利空间
    """
    history = []
    print(f"正在为 Market ID: {market_id} 启动 24 小时模拟回测...")
    
    # 为了演示速度，这里只进行 10 次抓取 (模拟 10 分钟窗口)
    for i in range(10):
        try:
            url = f"https://clob.polymarket.com/order-book/{market_id}"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                bids = [float(b['price']) for b in data.get('bids', [{'price': 0}])]
                asks = [float(a['price']) for a in data.get('asks', [{'price': 1}])]
                
                if bids and asks:
                    spread = asks[0] - bids[0]
                    history.append(spread)
                    print(f"[{i+1}/10] 记录 Spread: {spread:.4f}")
            time.sleep(2) # 模拟频率
        except Exception as e:
            print(f"数据读取异常: {e}")
            
    # 计算 EV (正期望值)
    if history:
        avg_spread = np.mean(history)
        print(f"--- 回测总结 ---")
        print(f"平均买卖价差: {avg_spread:.4f}")
        print(f"预计 EV: {'正向 (建议执行)' if avg_spread > 0.02 else '负向 (风险较高)'}")

if __name__ == "__main__":
    for m_id in MARKET_IDS:
        simulate_backtest(m_id)
