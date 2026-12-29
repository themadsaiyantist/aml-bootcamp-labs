import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
has_year = listings.dropna(subset=["year_built"])
columns = ["year_built", "distance_km"]
X_train, X_test, y_train, y_test = train_test_split(
    has_year[columns], has_year["price"], test_size=0.2, random_state=42
)

scaler = StandardScaler()
train_z = scaler.fit_transform(X_train)  # fit and scale, one call
test_z = scaler.transform(X_test)        # the training rows' numbers
print(np.round(scaler.mean_, 2))         # [1990.33    5.53]
print(np.round(scaler.scale_, 2))        # [22.61  3.04]
values = X_train.to_numpy()
print(np.allclose(scaler.mean_, values.mean(axis=0)))
print(np.allclose(scaler.scale_, values.std(axis=0)))
for side in [train_z, test_z]:
    print(np.round(side.mean(axis=0), 3), np.round(side.std(axis=0), 3))
back = scaler.inverse_transform(test_z)
print(np.allclose(back, X_test))            # True
new = pd.DataFrame({"year_built": [2024.0], "distance_km": [6.0]})
print(np.round(scaler.transform(new), 3))   # [[1.489 0.153]]
print(StandardScaler().fit_transform(new))  # [[0. 0.]]
# The model gets [[1.489 0.153]], the listing measured on the
# training rows' scale. The zeros describe no listing at all.

train_rows, test_rows = train_test_split(
    listings, test_size=0.2, random_state=42
)
years = train_rows[["year_built"]]
gap_scaler = StandardScaler().fit(years)
print(gap_scaler.n_samples_seen_)           # 2290.0
print(years["year_built"].isna().sum())     # 110
# 110
print(np.isnan(gap_scaler.transform(years)).sum())
