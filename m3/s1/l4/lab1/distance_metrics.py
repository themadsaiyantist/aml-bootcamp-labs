import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    root_mean_squared_error,
)
from sklearn.model_selection import train_test_split

data = pd.read_csv("listings.csv").dropna(subset=["area_sqm"])
X = data[["area_sqm", "distance_km"]]
y = data["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
model = LinearRegression().fit(X_train, y_train)

train_res = y_train - model.predict(X_train)
test_pred = model.predict(X_test)
test_res = y_test - test_pred
print(np.isclose(train_res.mean(), 0))  # True
print(round(test_res.sum()))            # -2963356
print(round(test_res.mean()))           # -5154
# it predicts new listings about 5,154 too high on average
mae = mean_absolute_error(y_test, test_pred)
mse = mean_squared_error(y_test, test_pred)
rmse = root_mean_squared_error(y_test, test_pred)
# 83,663 12,393,113,124 111,324
print(f"{mae:,.0f} {mse:,.0f} {rmse:,.0f}")

mae_hand = np.abs(test_res).mean()
mse_hand = (test_res ** 2).mean()
# 83,663 12,393,113,124 111,324
print(f"{mae_hand:,.0f} {mse_hand:,.0f} {np.sqrt(mse_hand):,.0f}")
print(f"{rmse - mae:,.0f}")  # 27,662
# area alone: 87,952, 116,753 and 28,802 on the same 575 listings,
# so distance lowers both misses and barely moves the gap
big = np.abs(test_res) > 300_000
print(big.sum())  # 11
kept = (~big).to_numpy()
kept_mae = mean_absolute_error(y_test[kept], test_pred[kept])
kept_rmse = root_mean_squared_error(y_test[kept], test_pred[kept])
gap = kept_rmse - kept_mae
# 77,811 98,267 20,457
print(f"{kept_mae:,.0f} {kept_rmse:,.0f} {gap:,.0f}")
