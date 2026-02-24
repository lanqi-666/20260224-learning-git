import akshare as ak
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==================== 第一步：获取数据 ====================
print("1. 获取股票列表...")
# 获取所有A股代码和名称
stock_list = ak.stock_info_a_code_name()
stock_codes = stock_list['code'].tolist()[:50]  # 只取前50只，加快速度

# 获取收盘价数据
print("2. 下载历史数据...")
all_data = {}
for code in stock_codes[:30]:  # 再限制到30只，更快
    try:
        df = ak.stock_zh_a_hist(symbol=code, period="daily", 
                               start_date="20230101", end_date="20231231",
                               adjust="qfq")  # 前复权
        if not df.empty:
            all_data[code] = df['收盘']  # 只要收盘价
            print(f"  已下载 {code}")
    except:
        continue

# 合并数据
price_df = pd.DataFrame(all_data)
print(f"数据获取完成，共 {len(price_df.columns)} 只股票")

# ==================== 第二步：小市值策略回测 ====================
def simple_small_cap_backtest(price_df, initial_capital=100000, hold_num=5, rebalance_days=20):
    """
    最简单的小市值策略回测
    price_df: 股票价格DataFrame
    initial_capital: 初始资金
    hold_num: 持仓股票数量
    rebalance_days: 调仓周期
    """
    capital = initial_capital  # 现金
    positions = {}  # 持仓 {股票代码: 股数}
    equity = []  # 每日资产总值
    dates = price_df.index
    
    # 简化：假设每天都可以交易（实际应该检查停牌）
    for i, date in enumerate(dates):
        # 如果是调仓日（第一天或每隔rebalance_days天）
        if i == 0 or i % rebalance_days == 0:
            # 1. 卖出所有持仓
            for code, shares in positions.items():
                if code in price_df.columns:
                    price = price_df.loc[date, code]
                    if not np.isnan(price):
                        capital += shares * price
            
            positions = {}  # 清空持仓
            
            # 2. 选择小市值股票（用价格最低代替）
            today_prices = price_df.loc[date]
            valid_stocks = today_prices.dropna()  # 去掉停牌
            
            if len(valid_stocks) >= hold_num:
                # 选择价格最低的hold_num只股票
                selected = valid_stocks.nsmallest(hold_num).index.tolist()
                
                # 3. 等权重买入
                money_per_stock = capital / hold_num
                
                for code in selected:
                    price = price_df.loc[date, code]
                    if price > 0:
                        shares = int(money_per_stock / price)  # 取整股
                        if shares > 0:
                            positions[code] = shares
                            capital -= shares * price
        
        # 计算当日资产总值
        total_value = capital
        for code, shares in positions.items():
            if code in price_df.columns:
                price = price_df.loc[date, code]
                if not np.isnan(price):
                    total_value += shares * price
        
        equity.append(total_value)
    
    return equity

# ==================== 第三步：运行回测 ====================
print("3. 运行回测策略...")
equity_curve = simple_small_cap_backtest(price_df, 
                                        initial_capital=100000,
                                        hold_num=5,
                                        rebalance_days=20)

# ==================== 第四步：计算收益 ====================
returns = pd.Series(equity_curve).pct_change().dropna()
total_return = (equity_curve[-1] / 100000 - 1) * 100  # 总收益百分比

# 年化收益率
days = len(equity_curve)
annual_return = ((equity_curve[-1] / 100000) ** (252/days) - 1) * 100

# 最大回撤
cum_max = pd.Series(equity_curve).cummax()
drawdown = (pd.Series(equity_curve) - cum_max) / cum_max * 100
max_drawdown = drawdown.min()

# ==================== 第五步：显示结果 ====================
print("\n" + "="*50)
print("回测结果（2023年）")
print("="*50)
print(f"初始资金: 100,000 元")
print(f"最终资产: {equity_curve[-1]:.2f} 元")
print(f"总收益率: {total_return:.2f}%")
print(f"年化收益率: {annual_return:.2f}%")
print(f"最大回撤: {max_drawdown:.2f}%")
print(f"交易天数: {days} 天")

# ==================== 第六步：画图 ====================
plt.figure(figsize=(12, 8))

# 1. 资金曲线
plt.subplot(2, 1, 1)
plt.plot(equity_curve, linewidth=2)
plt.axhline(y=100000, color='r', linestyle='--', alpha=0.5, label='初始资金')
plt.title('资金曲线', fontsize=14)
plt.ylabel('资产总值（元）')
plt.legend()
plt.grid(True, alpha=0.3)

# 2. 回撤曲线
plt.subplot(2, 1, 2)
plt.fill_between(range(len(drawdown)), drawdown, 0, 
                 color='red', alpha=0.3)
plt.axhline(y=0, color='black', linestyle='-', alpha=0.3)
plt.title('回撤曲线', fontsize=14)
plt.xlabel('交易日')
plt.ylabel('回撤（%）')
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

print("\n✅ 回测完成！")