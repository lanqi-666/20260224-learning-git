import akshare as ak
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df_hist = ak.stock_zh_a_hist(
    symbol="000001",        # 股票代码（6位数字）
    period="daily",         # 周期：daily日线，weekly周线，monthly月线
    start_date="20251201",  # 开始日期：YYYYMMDD
    end_date="20251230",    # 结束日期：YYYYMMDD            
)
print(df_hist)
df = pd.DataFrame([[1,2,3,4,1], [5,6,7,8,9]], index = [3,4], columns = ['a', 'b', 'c', 'd', 'e'])
df1 = pd.DataFrame([[1,2,3,4,1], [5,9,7,8,9]])
df2 = pd.DataFrame([[1,2,3,4,1], [np.nan,9,7,8,10]])

df_mixed = pd.DataFrame({
    'date_str': ['2023-01-01', '2023/01/02', 'Jan 3, 2023', '01-04-2023', '2023.01.05'],
    'value': [100, 105, 110, 115, 120]
})



df_mixed['date_dt'] = pd.to_datetime(df_mixed['date_str'], format = 'mixed')
print(df_mixed)
n = 10
df3 = pd.Series([1, np.nan, 2], index = [8,7,9], name = 'abc')

df4 = pd.DataFrame(columns = range(5))

df5  =pd.DataFrame({'a': [1,2], 'b': [3,4]})
df6  =pd.DataFrame({'a': [1,2,3], 'c': [3,4, 5]})
df7 = pd.concat([df5, df6], axis = 1)



