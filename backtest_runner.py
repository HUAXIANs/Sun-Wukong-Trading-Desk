import time
import requests
import csv
from datetime import datetime

# BTC-updown-5m 目标 URL
URL = "https://gamma-api.polymarket.com/events/btc-updown-5m-1773048300"
LOG_FILE = "polymarket_backtest.csv"

def run_backtest_loop():
    print("--- 仲达正在启动 24H 影子回测引擎 ---")
    print(f"数据将存入: {LOG_FILE}")
    
    # 初始化 CSV
    with open(LOG_FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Timestamp", "Question", "Price_Yes", "Price_No"])
    
    # 模拟循环 (此处使用计数器替代真实的24小时阻塞)
    for _ in range(1440): # 1440次 * 1分钟 = 24小时
        try:
            response = requests.get(URL)
            data = response.json()
            markets = data.get('markets', [])
            
            with open(LOG_FILE, 'a', newline='') as f:
                writer = csv.writer(f)
                for m in markets:
                    writer.writerow([
                        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        m.get('question'),
                        m.get('price'),
                        "N/A" # 简化版
                    ])
            print(f"[{datetime.now().strftime('%H:%M:%S')}] 数据记录成功，EV 持续监控中...")
        except Exception as e:
            print(f"监控异常: {e}")
        
        time.sleep(60) # 每分钟采集一次

if __name__ == "__main__":
    run_backtest_loop()