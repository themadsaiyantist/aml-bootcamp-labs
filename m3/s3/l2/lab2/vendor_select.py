import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.feature_selection import SelectKBest, f_regression
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

listings = pd.read_csv("listings.csv")
rng = np.random.default_rng(42)
vendor = [f"noise_{i}" for i in range(100)]
noise = pd.DataFrame(
    rng.normal(0, 1, size=(len(listings), 100)), columns=vendor
)
table = pd.concat([listings, noise], axis=1)
train, test = train_test_split(table, test_size=0.2, random_state=42)
fit_rows, val_rows = train_test_split(
    train, test_size=0.25, random_state=42
)
team = fit_rows.sample(n=800, random_state=42)

numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms"]
nominal = ["neighborhood", "property_type", "energy_rating"]
features = numeric + nominal + ["condition"]
columns = features + vendor
levels = ["poor", "fair", "good", "excellent"]


def vendor_pipe(k):
    numeric_steps = Pipeline([
        ("impute", SimpleImputer(strategy="median", add_indicator=True)),
        ("scale", StandardScaler()),
    ])
    # remainder="passthrough" hands the vendor's columns on untouched
    prep = ColumnTransformer([
        ("num", numeric_steps, numeric),
        ("cat", OneHotEncoder(sparse_output=False), nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ], remainder="passthrough")
    return Pipeline([
        ("prep", prep.set_output(transform="pandas")),
        ("select", SelectKBest(f_regression, k=k)),
        ("model", LinearRegression()),
    ])


val_r2 = {}
for k in [10, 20, 30, 40, 60, 80, 100, 126]:
    pipe = vendor_pipe(k).fit(team[columns], team["price"])
    kept = pipe["select"].get_feature_names_out()
    bought = sum(name.startswith("remainder__") for name in kept)
    val_r2[k] = round(pipe.score(val_rows[columns], val_rows["price"]), 3)
    print(k, val_r2[k], bought)
best_k = max(val_r2, key=val_r2.get)
chosen = vendor_pipe(best_k).fit(team[columns], team["price"])
select = chosen["select"]
scores = pd.Series(select.scores_, index=select.feature_names_in_)
is_vendor = scores.index.str.startswith("remainder__")
is_kept = scores.index.isin(select.get_feature_names_out())
print(best_k)
print(scores[is_vendor & is_kept].sort_values(ascending=False).round(1))
print(scores[~is_vendor & ~is_kept].sort_values(ascending=False).round(1))

final = vendor_pipe(best_k)
both_sets = pd.concat([team, val_rows])
final.fit(both_sets[columns], both_sets["price"])
print(round(final.score(test[columns], test["price"]), 3))
