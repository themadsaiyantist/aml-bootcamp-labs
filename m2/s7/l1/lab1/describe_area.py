import numpy as np
import pandas as pd

df = pd.read_csv("housing.csv").drop_duplicates()
area = df["area_sqm"].dropna()
below = (area < area.mean()).mean()

print(len(area))                         # 189
print(f"{area.mean():.1f}")              # 123.7
print(f"{area.median():.1f}")            # 102.4
print(round(below, 2))                   # 0.75
print(df["year_built"].mode().tolist())  # [1988, 1992]
# Two values, because 1988 and 1992 tie for the most
# frequent year, and mode() returns every tied value.
arr = area.to_numpy()
span = area.max() - area.min()
iqr = area.quantile(0.75) - area.quantile(0.25)

print(f"{area.std():.1f}")              # 211.4
print(f"{np.std(arr):.1f}")             # 210.9
print(f"{np.std(arr, ddof=1):.1f}")     # 211.4
print(f"{span:.1f}")                    # 2373.6
print(f"{iqr:.1f}")                     # 40.3
print(round(area.skew(), 2))            # 9.63
print(round(np.log1p(area).skew(), 2))  # 3.05
small = area[area < 1000]
small_iqr = small.quantile(0.75) - small.quantile(0.25)

print(len(small))               # 187
print(f"{small.mean():.1f}")    # 102.3
print(f"{small.median():.1f}")  # 102.3
print(f"{small.std():.1f}")     # 28.9
print(f"{small_iqr:.1f}")       # 38.8
print(round(small.skew(), 2))   # 0.09
# Report the median, 102.4, and the IQR, 40.3: two listings above
# 1,000 square meters pull the mean to 123.7 and the standard
# deviation to 211.4, and the median and the IQR barely notice.
