import pandas as pd
date1 = pd.to_datetime("2024-02-04")
date2 = pd.to_datetime("2024-02-10")
print(type(date1))
print(type((date1 - date2)))
print(type(pd.Timedelta(days=1)))
print(date1)
print(date1 + pd.Timedelta(weeks = 1))
a = pd.Series(pd.to_datetime(["2024-02-04", "2024-03-15", "2024-07-20"]))
print(a.dt.month)
b = pd.DataFrame({'dates': ["2024-02-04", "2024-03-15", "2024-07-20"]})
b['dates'] = pd.to_datetime(b["dates"])
print(1)

