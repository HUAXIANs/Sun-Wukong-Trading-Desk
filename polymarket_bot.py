# Polymarket 实时监控引擎
import requests
import json

API_KEY = "019cd1e5-eb96-7ea3-96d6-fd5c5f0944cb"
API_SECRET = "nnb3_ZjLWTvwuJX6Pmp5w1jZyqv2-nh3ZFev4vDuFNw="
PASSPHRASE = "2176390ac8580cfe0eb5be0bcf5553eeb990dd4ef8125b230396d7a3ce811b20"

def get_market_orders(condition_id):
    """
    通过 API 读取指定市场的订单簿数据
    """
    base_url = "https://clob.polymarket.com"
    url = f"{base_url}/order-book/{condition_id}"
    headers = {
        "Content-Type": "application/json",
        "API-KEY": API_KEY,
        "PASSPHRASE": PASSPHRASE,
        "TIMESTAMP": str(int(time.time()))
    }
    # 注意：真实签名需要 HMAC 逻辑，此处为演示连接性
    response = requests.get(url, headers=headers)
    return response.json()

print("引擎已就绪，已录入 API 凭证。")