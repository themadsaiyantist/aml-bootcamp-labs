import pandas as pd

housing = pd.read_csv("housing.csv")
target = housing["price"]
features = housing[["area_sqm", "rooms", "year_built"]]
print(features.shape)                   # (209, 3)
print(list(features.columns))           # ['area_sqm', 'rooms', 'year_built']

by_label = housing.loc[10:14, ["price", "neighborhood"]]
by_position = housing.iloc[10:14, [0, 4]]
print(len(by_label), len(by_position))  # 5 4
# .loc includes the end label 14, .iloc stops before position 14.
downtown = housing[housing["neighborhood"] == "Downtown"]
print(downtown.index[:4])
print(downtown.loc[0:30, ["price", "rooms"]])
print(downtown.iloc[0:3, [0, 2]])
