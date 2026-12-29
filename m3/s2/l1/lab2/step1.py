import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, SGDRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler, RobustScaler, StandardScaler

listings = pd.read_csv("listings.csv")
both = listings.dropna(subset=["area_sqm", "year_built"])
features = ["area_sqm", "distance_km", "year_built"]
X_train, X_test, y_train, y_test = train_test_split(
    both[features], both["price"], test_size=0.2, random_state=42
)

plain = LinearRegression().fit(X_train, y_train)
plain_pred = plain.predict(X_test)
# 0.568
print(round(r2_score(y_test, plain_pred), 3))
print(np.round(plain.coef_))  # [  3563. -17362.   1615.]

for scaler in [StandardScaler(), MinMaxScaler(), RobustScaler()]:
    scaler.set_output(transform="pandas")
    train_frame = scaler.fit_transform(X_train)
    test_frame = scaler.transform(X_test)
    linear = LinearRegression().fit(train_frame, y_train)
    same = np.allclose(linear.predict(test_frame), plain_pred)
    sgd = SGDRegressor(random_state=42).fit(train_frame, y_train)
    sgd_r2 = round(r2_score(y_test, sgd.predict(test_frame)), 3)
    print(scaler, np.round(linear.coef_), same, sgd_r2)
raw_sgd = SGDRegressor(random_state=42).fit(X_train, y_train)
raw_sgd_r2 = r2_score(y_test, raw_sgd.predict(X_test))
print(f"{raw_sgd_r2:.3e}")  # -1.392e+19
print(linear.feature_names_in_)
# The StandardScaler weights: each is the change in price for one
# standard deviation of its feature, a typical difference between
# listings, so area, 159,848, moves a price most, then distance and
# year. The raw weights rank distance first only because they are per
# unit, and a kilometer is a large part of distance's spread where a
# square meter is a small part of area's. MinMaxScaler's span the
# whole training range, which its two most extreme listings set.
