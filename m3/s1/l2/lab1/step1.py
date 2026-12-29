import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from memorizer import Memorizer

listings = pd.read_csv("listings.csv").dropna(subset=["area_sqm"])
X = listings[["area_sqm"]]
y = listings["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(X_train.shape, X_test.shape)  # (2300, 1) (575, 1)
print(y_train.shape, y_test.shape)  # (2300,) (575,)
# 0, no label on both sides
print(X_train.index.isin(X_test.index).sum())
# True, the two sides hold every listing
print(len(X_train) + len(X_test) == len(listings))
memorizer = Memorizer().fit(X_train, y_train)
model = LinearRegression().fit(X_train, y_train)
for name, fitted in {"memorizer": memorizer, "linear": model}.items():
    train_mae = np.abs(y_train - fitted.predict(X_train)).mean()
    test_mae = np.abs(y_test - fitted.predict(X_test)).mean()
    print(name, round(train_mae), round(test_mae))

found = [tuple(row) in memorizer.prices_ for row in X_test.to_numpy()]
print(len(memorizer.prices_), sum(found))
# 2,300 training listings share 1,182 areas, and a key keeps the
# last price stored under it, so 1,117 training rows get back a
# price other than their own.
predicted = model.predict(X_test)
print(X_test.iloc[0, 0], y_test.iloc[0])  # 123.2 342000
print(round(predicted[0]))                # 461717
# y_test.loc[0] raises KeyError: 0, listing 0 is a training row
