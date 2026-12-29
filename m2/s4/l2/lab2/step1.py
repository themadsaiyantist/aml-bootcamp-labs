import pandas as pd

housing = pd.read_csv("housing.csv")
in_area = housing["neighborhood"].isin(["Southgate", "Northend"])
mid_size = housing["rooms"].between(2, 4)
print(len(housing[in_area & mid_size]))

low = (housing["price"] < 250000).sum()
high = (housing["price"] >= 250000).sum()
print(low, high, low + high)
print(housing["price"].notna().sum())
# 20 listings have no price, and a missing price is False in both tests.

housing["price_band"] = "unknown"
housing.loc[housing["price"] < 250000, "price_band"] = "low"
housing.loc[housing["price"] >= 250000, "price_band"] = "high"
print(housing["price_band"].value_counts())

housing[housing["price"] > 1000000]["price_band"] = "extreme"
print((housing["price_band"] == "extreme").sum())
