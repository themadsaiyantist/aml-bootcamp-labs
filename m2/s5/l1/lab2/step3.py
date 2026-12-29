import pandas as pd

rate = pd.Series([6.9, None, 7.1, None],
                 index=["2024-01", "2024-02", "2024-03", "2024-04"])
print(rate.ffill())
