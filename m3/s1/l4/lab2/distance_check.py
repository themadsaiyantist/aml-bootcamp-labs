import matplotlib.pyplot as plt
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_absolute_percentage_error,
    r2_score,
)
from sklearn.model_selection import train_test_split

data = pd.read_csv("listings.csv").dropna(subset=["area_sqm"])
X = data[["area_sqm", "distance_km"]]
y = data["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

dist_model = LinearRegression().fit(X_train[["distance_km"]], y_train)
dist_pred = dist_model.predict(X_test[["distance_km"]])
baseline = DummyRegressor().fit(X_train, y_train)
base_pred = baseline.predict(X_test)
for name, pred in [("distance", dist_pred), ("baseline", base_pred)]:
    r2 = r2_score(y_test, pred)
    mae = mean_absolute_error(y_test, pred)
    print(name, f"{r2:.6f}", f"{mae:,.0f}")
# distance alone explains almost none of the spread, and its
# average miss is within a few hundred of the baseline's
model = LinearRegression().fit(X_train, y_train)
test_pred = model.predict(X_test)
test_r2 = r2_score(y_test, test_pred)
score = model.score(X_test, y_test)
print(round(test_r2, 3))  # 0.605
print(round(score, 3))    # 0.605

check = data.loc[X_test.index].assign(
    predicted=test_pred, residual=y_test - test_pred
)
fig, ax = plt.subplots(figsize=(8, 5))
points = ax.scatter(check["predicted"], check["residual"], alpha=0.4)
ax.axhline(0, color="black", linestyle="--")
ax.set_xlabel("Predicted price")
ax.set_ylabel("Residual, price minus prediction")
ax.set_title("Price on area and distance, test listings")
fig.savefig("distance_residuals.png", dpi=150, bbox_inches="tight")
# 575 1
print(len(points.get_offsets()), len(ax.lines))
plt.close(fig)

labels = ["q1", "q2", "q3", "q4"]
check["quarter"] = pd.qcut(check["predicted"], q=4, labels=labels)
print(check.groupby("quarter")["residual"].std().round(0))
by_hood = check.groupby("neighborhood")["residual"].mean()
print(by_hood.sort_values().round(0))
mape = mean_absolute_percentage_error(y_test, test_pred)
print(f"{mape:.1%}")  # 23.0%
# the spread still grows from 65,467 to 150,862, a fan, and the
# neighborhood means still run from -93,202 to 139,864: distance
# changed the misses without removing either pattern
