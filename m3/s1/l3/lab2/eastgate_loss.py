import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, QuantileRegressor
from sklearn.model_selection import train_test_split

listings = pd.read_csv("listings.csv")
eastgate = listings[listings["neighborhood"] == "Eastgate"]
eastgate = eastgate.dropna(subset=["area_sqm"])
prices = eastgate["price"].to_numpy()
print(len(prices))                        # 331

candidates = np.arange(0, 2_000_001, 1_000)
abs_losses = np.array([np.mean(np.abs(prices - c)) for c in candidates])
print(candidates[np.argmin(abs_losses)])  # 542000
print(np.median(prices))                  # 542000.0

c = 500_000
at_or_below = np.sum(prices <= c)
above = np.sum(prices > c)
here = np.mean(np.abs(prices - c))
up = np.mean(np.abs(prices - (c + 1_000)))
print(at_or_below, above)                 # 136 195
print(round(up - here, 2))                # -178.25
counted = 1_000 * (at_or_below - above) / len(prices)
print(round(counted, 2))                  # -178.25
X, y = eastgate[["area_sqm"]], eastgate["price"]
squared_fit = LinearRegression().fit(X, y)
absolute_fit = QuantileRegressor(quantile=0.5, alpha=0.0).fit(X, y)
for fit in [squared_fit, absolute_fit]:
    residuals = y - fit.predict(X)
    slope, intercept = round(fit.coef_[0], 1), round(fit.intercept_)
    sq_loss = np.mean(residuals ** 2)
    abs_loss = np.mean(np.abs(residuals))
    print(slope, intercept, f"{sq_loss:,.0f}", f"{abs_loss:,.0f}")

trimmed = eastgate.sort_values("price").iloc[:-3]
X_t, y_t = trimmed[["area_sqm"]], trimmed["price"]
squared_t = LinearRegression().fit(X_t, y_t)
absolute_t = QuantileRegressor(quantile=0.5, alpha=0.0).fit(X_t, y_t)
for before, after in [(squared_fit, squared_t), (absolute_fit, absolute_t)]:
    moved = after.coef_[0] - before.coef_[0]
    print(round(after.coef_[0], 1), round(moved, 1))
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
squared_model = LinearRegression().fit(X_train, y_train)
median_model = QuantileRegressor(quantile=0.5, alpha=0.0).fit(X_train, y_train)
train_loss = np.mean((y_train - squared_model.predict(X_train)) ** 2)
print(f"{train_loss:,.0f}")
for model in [squared_model, median_model]:
    test_mae = np.abs(y_test - model.predict(X_test)).mean()
    print(f"{test_mae:,.0f}")
# the two test errors go to the pricing team, in currency, on 67
# listings neither model saw, and the training loss stays here
