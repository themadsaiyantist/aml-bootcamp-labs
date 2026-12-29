import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms",
           "bathrooms", "price"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
X = listings[numeric + nominal + ["condition"]]
y = listings["sold_in_30_days"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)


def make_prep():
    impute = SimpleImputer(strategy="median", add_indicator=True)
    return ColumnTransformer([
        ("num", make_pipeline(impute, StandardScaler()), numeric),
        ("cat", OneHotEncoder(sparse_output=False), nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ])


def to_odds(p):
    return p / (1 - p)


model = make_pipeline(make_prep(), LogisticRegression())
model.fit(X_train, y_train)
proba = model.predict_proba(X_test)[:, 1]
sold = y_test.to_numpy()
print(model.classes_)  # [False  True]
print(round(proba[sold].mean(), 3), round(proba[~sold].mean(), 3))
names = model[0].get_feature_names_out()
weights = pd.Series(model[-1].coef_[0], index=names)
step = weights["cond__condition"]
print(round(step, 3), round(np.exp(step), 3))

moves = [("poor", "fair"), ("excellent", "poor")]
for start, end in moves:
    listing = X_test[X_test["condition"] == start].head(1)
    changed = listing.assign(condition=end)
    before = model.predict_proba(listing)[0, 1]
    after = model.predict_proba(changed)[0, 1]
    factor = to_odds(after) / to_odds(before)
    print(listing.index[0], round(before, 3), round(after, 3), round(factor, 3))
print(round(np.exp(-3 * step), 3))
# Excellent to poor is three levels down: the log-odds lose 3 * 0.401,
# so the odds are divided by 1.493 three times, a factor of 0.301 from the unrounded weight.
for C in [0.05, 0.5, 5.0]:
    held = make_pipeline(make_prep(), LogisticRegression(C=C))
    held.fit(X_train, y_train)
    w = pd.Series(held[-1].coef_[0], index=names)
    print(C, w.abs().idxmax(), round(w.abs().max(), 3),
          round(w["cond__condition"], 3))

sparse = make_pipeline(
    make_prep(),
    LogisticRegression(solver="saga", l1_ratio=1.0, C=0.05, random_state=42),
)
sparse.fit(X_train, y_train)
kept = pd.Series(sparse[-1].coef_[0], index=names)
print((kept == 0).sum())  # 23
print(kept[kept != 0].round(3))
# The condition weight claims that one level better, all else held,
# multiplies a listing's odds of a sale by 1.493. A stronger cost
# shrinks it to 0.256 at C=0.05, a weaker one lets it grow to 0.422
# at C=5, and the absolute cost at C=0.05 keeps it as one of four.
tight = make_pipeline(make_prep(), LogisticRegression(C=100.0))
tight.fit(X_train, y_train)
print(tight.predict(X_test).mean())
print(round(tight.predict_proba(X_test)[:, 0].mean(), 3))
print(round(tight[-1].coef_[0][5], 3))
chance = tight.predict_proba(X_test)[:, 1]
price_w = tight[-1].coef_[0][5]
print(round(chance.mean(), 3))    # 0.207
print(round(np.exp(price_w), 3))  # 0.214
