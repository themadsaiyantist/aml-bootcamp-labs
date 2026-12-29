import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

listings = pd.read_csv("listings.csv")
data = listings.dropna(subset=["area_sqm"])
train, test = train_test_split(data, test_size=0.2, random_state=42)
y_train, y_test = train["price"], test["price"]

grades = ["G", "F", "E", "D", "C", "B", "A"]
ordinal = OrdinalEncoder(categories=[grades + [np.nan]])
ordinal.fit(train[["energy_rating"]])
probe = pd.DataFrame({"energy_rating": ["G", "D", "A", np.nan]})
print(ordinal.transform(probe)[:, 0])  # [ 0.  3.  6. nan]
codes = ordinal.transform(train[["energy_rating"]])
X_codes = np.column_stack([train["area_sqm"], codes])
try:
    LinearRegression().fit(X_codes, y_train)
except ValueError as err:
    print(str(err).splitlines()[0])    # Input X contains NaN.
# the 198 gaps stay nan, and LinearRegression needs them filled
# first, from the training rows, which Lesson 3.2.3 does
rating = OneHotEncoder(sparse_output=False, drop="first")
rating.set_output(transform="pandas")
rating.fit(train[["energy_rating"]])
print(rating.get_feature_names_out())


def with_area(encoder, rows):
    encoded = encoder.transform(rows[["energy_rating"]])
    return pd.concat([rows[["area_sqm"]], encoded], axis=1)


model = LinearRegression().fit(with_area(rating, train), y_train)
print(pd.Series(model.coef_, index=model.feature_names_in_).round(0))
test_pred = model.predict(with_area(rating, test))
mae = np.abs(y_test - test_pred).mean()
print(round(mae))  # 87496
# Measured from A, the first rating and the baseline. The gap's
# -41388 falls between C at -33272 and D at -48837.
rated = train.dropna(subset=["energy_rating"])
strict = OneHotEncoder(sparse_output=False, drop="first")
strict.fit(rated[["energy_rating"]])
try:
    strict.transform(test[["energy_rating"]])
except ValueError as err:
    print(err)

a_plus = pd.DataFrame({"area_sqm": [85.0], "energy_rating": ["A+"]})
try:
    with_area(rating, a_plus)
except ValueError as err:
    print(err)
