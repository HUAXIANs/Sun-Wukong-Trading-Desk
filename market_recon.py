import requests

def fetch_top_markets():
    """
    原生调用 Polymarket API 获取当前活跃的预测市场
    无需 SDK，直接使用 requests 库
    """
    url = "https://gamma-api.polymarket.com/markets"
    params = {
        "active": "true",
        "closed": "false",
        "limit": 5
    }
    try:
        response = requests.get(url, params=params)
        markets = response.json()
        
        print("--- 侦察结果：当前活跃市场 ---")
        for i, m in enumerate(markets):
            question = m.get('question', '未知市场')
            token_ids = m.get('clobTokenIds', [])
            print(f"{i+1}. {question}")
            print(f"   Token IDs: {token_ids}")
            print("-" * 30)
            
    except Exception as e:
        print(f"侦察失败: {e}")

if __name__ == "__main__":
    fetch_top_markets()