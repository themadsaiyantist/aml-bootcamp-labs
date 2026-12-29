from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor
from price_models import (
    X_fit, X_test, X_train, X_val, y_fit, y_test, y_train, y_val,
    fill, make_prep, numeric,
)


def numbers_tree(min_samples_leaf=1):
    only_numbers = ColumnTransformer([("num", "passthrough", numeric)])
    tree = DecisionTreeRegressor(
        min_samples_leaf=min_samples_leaf, random_state=42
    )
    return make_pipeline(only_numbers, tree)


grown = numbers_tree().fit(X_fit, y_fit)
# 28 1786
print(grown[-1].get_depth(), grown[-1].get_n_leaves())
fit_r2 = grown.score(X_fit, y_fit)
val_r2 = grown.score(X_val, y_val)
print(round(fit_r2, 3), round(val_r2, 3))  # 1.0 0.311

leaf_val = {}
for leaf in [1, 5, 10, 20, 50, 100]:
    tree = numbers_tree(leaf).fit(X_fit, y_fit)
    leaf_val[leaf] = round(tree.score(X_val, y_val), 3)
print(leaf_val)
best_leaf = max(leaf_val, key=leaf_val.get)
chosen = numbers_tree(best_leaf).fit(X_train, y_train)
print(best_leaf, round(chosen.score(X_test, y_test), 3))
# At best 0.657 on the validation rows, against 0.794 with the
# encoded columns: without them, no leaf size comes close.
linear = make_pipeline(make_prep(fill()), LinearRegression())
linear.fit(X_train, y_train)
print(X_train["distance_km"].max())  # 12.0
listing = X_test.iloc[[0]].copy()
for km in [4.9, 12.0, 20.0, 40.0]:
    listing["distance_km"] = km
    tree_price = chosen.predict(listing)[0]
    linear_price = linear.predict(listing)[0]
    print(km, round(tree_price), round(linear_price))
# Past 12.0 km the tree keeps one leaf's price, 189,600. The linear
# pipeline falls by about 6,171 for each extra kilometer, below zero
# by 40.
