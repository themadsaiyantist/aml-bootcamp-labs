import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder

listings = pd.read_csv("listings.csv")
data = listings.dropna(subset=["area_sqm"])
train, test = train_test_split(data, test_size=0.2, random_state=42)
y_train, y_test = train["price"], test["price"]

try:
    LinearRegression().fit(train[["area_sqm", "property_type"]], y_train)
except ValueError as err:
    print(err)  # could not convert string to float: 'apartment'

default = OneHotEncoder().fit(train[["property_type"]])
print(default.categories_)
print(default.get_feature_names_out())
print(type(default.transform(train[["property_type"]])))
full = OneHotEncoder(sparse_output=False).set_output(transform="pandas")
types_train = full.fit_transform(train[["property_type"]])
print(types_train.sum(axis=1).unique())  # [1.]
ones = np.ones(len(train))
design = np.column_stack([ones, train["area_sqm"], types_train])
# 5 4, the three type columns add up to the column of ones
print(design.shape[1], np.linalg.matrix_rank(design))

first = OneHotEncoder(sparse_output=False, drop="first")
first.set_output(transform="pandas")
first.fit(train[["property_type"]])


def with_area(encoder, rows):
    encoded = encoder.transform(rows[["property_type"]])
    return pd.concat([rows[["area_sqm"]], encoded], axis=1)


full_model = LinearRegression().fit(with_area(full, train), y_train)
first_model = LinearRegression().fit(with_area(first, train), y_train)
# -1647 24312
print(round(full_model.intercept_), round(first_model.intercept_))
weights = pd.Series(first_model.coef_, index=first_model.feature_names_in_)
print(weights.round(0))
full_pred = full_model.predict(with_area(full, test))
first_pred = first_model.predict(with_area(first, test))
mae = np.abs(y_test - first_pred).mean()
print(np.allclose(full_pred, first_pred))  # True
print(round(mae))                          # 87822
# 24312 is the apartment line at zero square meters, a listing that
# does not exist: an apartment is priced 24312 plus 3812 per square
# meter, a house 69490 less and a townhouse 8385 less at that area.
