import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sklearn.tree import DecisionTreeRegressor

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
features = numeric + nominal + ["condition"]
X_train, X_test, y_train, y_test = train_test_split(
    listings[features], listings["price"], test_size=0.2, random_state=42
)
X_fit, X_val, y_fit, y_val = train_test_split(
    X_train, y_train, test_size=0.25, random_state=42
)
prices = y_val.to_numpy()
var_val = np.var(y_val)


def tree_prep(num_cols):
    return ColumnTransformer([
        ("num", "passthrough", num_cols),
        ("cat", OneHotEncoder(sparse_output=False), nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ])


def make_tree():
    return make_pipeline(tree_prep(numeric), DecisionTreeRegressor(random_state=42))


even = make_tree().fit(X_fit.iloc[::2], y_fit.iloc[::2])
odd = make_tree().fit(X_fit.iloc[1::2], y_fit.iloc[1::2])
both = np.array([even.predict(X_val), odd.predict(X_val)])
averaged = both.mean(axis=0)
for pred in [both[0], both[1], averaged]:
    print(round(r2_score(y_val, pred), 3))
misses = prices - both
tree_sq = (misses ** 2).mean()
spread = np.var(both, axis=0).mean()
avg_sq = ((prices - averaged) ** 2).mean()
print((misses[0] * misses[1] < 0).sum())     # 196
print(np.isclose(avg_sq, tree_sq - spread))  # True
print(round(spread / var_val, 3))            # 0.107
def report(fitted):
    seen = fitted[:-1].transform(X_val)
    trees = fitted[-1].estimators_
    per_tree = np.array([tree.predict(seen) for tree in trees])
    tree_sq = ((prices - per_tree) ** 2).mean()
    spread = np.var(per_tree, axis=0).mean()
    three = [fitted.score(X_val, y_val), 1 - tree_sq / var_val, spread / var_val]
    return np.round(three, 3)


for bootstrap in [True, False]:
    for max_features in [1.0, 0.5]:
        forest = RandomForestRegressor(
            max_features=max_features, bootstrap=bootstrap, random_state=42
        )
        fitted = make_pipeline(tree_prep(numeric), forest).fit(X_fit, y_fit)
        print(bootstrap, max_features, report(fitted))
# Either way alone does most of the work: half the columns per split
# with every row, 0.848, nearly matches bootstrap samples with every
# column, 0.849, and the two together score 0.859. Without either,
# the trees spread 0.082 and the forest scores 0.663.
def half_forest(num_cols, n_estimators=100, oob_score=False):
    prep = ColumnTransformer([
        ("num", "passthrough", num_cols),
        ("cat", OneHotEncoder(sparse_output=False), nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ])
    forest = RandomForestRegressor(
        n_estimators=n_estimators,
        max_features=0.5,
        oob_score=oob_score,
        random_state=42,
    )
    return make_pipeline(prep, forest)


for n in [25, 50, 100, 200, 400]:
    fitted = half_forest(numeric, n, oob_score=True).fit(X_fit, y_fit)
    oob = fitted[-1].oob_score_
    print(n, round(oob, 3), round(fitted.score(X_val, y_val), 3))

out_of_bag = np.zeros(len(X_fit), dtype=int)
# the draws of the last forest fitted, the 400-tree one
for drawn in fitted[-1].estimators_samples_:
    out_of_bag += np.bincount(drawn, minlength=len(X_fit)) == 0
print(out_of_bag.min(), round(out_of_bag.mean(), 1), out_of_bag.max())
no_rooms = [col for col in numeric if col != "rooms"]
for num_cols in [numeric, no_rooms]:
    fitted = half_forest(num_cols).fit(X_train, y_train)
    names = fitted[:-1].get_feature_names_out()
    shares = pd.Series(fitted[-1].feature_importances_, index=names)
    print(shares.sort_values(ascending=False).head(5).round(3))
# Without rooms, area's share rose from 0.417 to 0.473, and the
# apartment column and bathrooms joined the five largest. A share is
# what the splits used, and it moves with the columns on offer.
# teammate A: a hundred trees, a hundred seeds, the same fit rows
preds = []
for seed in range(100):
    tree = DecisionTreeRegressor(random_state=seed)
    fitted = make_pipeline(tree_prep(numeric), tree).fit(X_fit, y_fit)
    preds.append(fitted.predict(X_val))
print(round(r2_score(y_val, np.mean(preds, axis=0)), 3))

# teammate B: two forests, averaged
first = make_pipeline(tree_prep(numeric), RandomForestRegressor(random_state=42))
second = make_pipeline(tree_prep(numeric), RandomForestRegressor(random_state=42))
first.fit(X_fit, y_fit)
second.fit(X_fit, y_fit)
pair = (first.predict(X_val) + second.predict(X_val)) / 2
print(round(r2_score(y_val, pair), 3))
same = np.array_equal(first.predict(X_val), second.predict(X_val))
print(same)  # True
