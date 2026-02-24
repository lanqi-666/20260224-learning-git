import os
import requests
import akshare as ak

# === 暴力清除所有代理相关的环境变量 ===
proxy_vars = ['http_proxy', 'https_proxy', 'HTTP_PROXY', 'HTTPS_PROXY', 
              'all_proxy', 'ALL_PROXY', 'ftp_proxy', 'FTP_PROXY']
for var in proxy_vars:
    os.environ[var] = ''  # 全部清空

# === 创建完全忽略系统代理的会话 ===
session = requests.Session()
session.trust_env = False  # 这是最关键的一行！告诉 requests 别管系统代理
session.headers.update({
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
})

# === 注入 akshare ===
ak.session = session

# === 你的代码继续 ===
import time
import random

print("准备请求数据，先礼貌地等待一会儿...")
time.sleep(random.uniform(10, 15))

try:
    df_hist = ak.stock_zh_a_hist(
        symbol="000001",
        period="daily",
        start_date="20251201",
        end_date="20251230"
    )
    print(df_hist)
except Exception as e:
    print(f"请求失败，错误信息: {e}")
    
    # 打印调试信息，看看代理设置还在不在
    print("\n=== 调试信息 ===")
    print("HTTP_PROXY:", os.environ.get('HTTP_PROXY'))
    print("HTTPS_PROXY:", os.environ.get('HTTPS_PROXY'))
    print("requests 信任环境代理?", session.trust_env)