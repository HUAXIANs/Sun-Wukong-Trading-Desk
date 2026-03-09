import requests
import time

def fetch_crypto_markets():
    """
    专门侦察 Crypto 相关的市场
    """
    url = "https://gamma-api.polymarket.com/markets"
    # Polymarket 的标签通常包含 crypto, bitcoin, ethereum 等
    params = {
        "active": "true",
        "closed": "false",
        "tag": "crypto"
    }
    try:
        response = requests.get(url, params=params)
        markets = response.json()
        print(f"--- 侦察到 {len(markets)} 个 Crypto 相关市场 ---")
        for m in markets[:5]:
            print(f"问题: {m.get('question')}")
            print(f"价格 (Yes): {m.get('price')}")
            print(f"Token IDs: {m.get('clobTokenIds')}")
            print("-" * 20)
    except Exception as e:
        print(f"侦察 Crypto 市场失败: {e}")

if __name__ == "__main__":
    fetch_crypto_markets()
