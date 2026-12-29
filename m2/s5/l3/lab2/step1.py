import pandas as pd

dates = pd.Series(["03/02/2024", "17/02/2024", "", "TBD", "28/12/2023", "05/01/2024"])

# (a) "" is text, so nothing is missing yet
print(dates.isna().sum())             # 0
listed = pd.to_datetime(dates, format="%d/%m/%Y", errors="coerce")
print(listed.isna().sum())            # 2
print(dates[listed.isna()].tolist())  # ['', 'TBD']

# (b) a missing date has no day name
print(listed.dt.day_name().tolist())
# (c) a fixed reference date, never today's
snapshot = pd.Timestamp("2024-03-01")
days = (snapshot - listed).dt.days
print(days.tolist())                   # [27.0, 13.0, nan, nan, 64.0, 56.0]
print((listed.dt.year == 2024).sum())  # 3
print((days > 30).sum())               # 2
