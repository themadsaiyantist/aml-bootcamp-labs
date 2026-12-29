import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from xgboost import XGBClassifier

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms"]
numeric_c = numeric + ["price"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
Xc = listings[numeric_c + nominal + ["condition"]]
sold = listings["sold_in_30_days"]
Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, sold, test_size=0.2, random_state=42, stratify=sold
)
Xc_fit, Xc_val, yc_fit, yc_val = train_test_split(
    Xc_train, yc_train, test_size=0.25, random_state=42, stratify=yc_train
)
# 1800 600 600
print(len(Xc_fit), len(Xc_val), len(Xc_test))

try:
    XGBClassifier(random_state=42).fit(Xc_fit, yc_fit)
except ValueError as err:
    print(str(err).split("Invalid columns:")[1])

prep = ColumnTransformer([
    ("num", "passthrough", numeric_c),
    ("cat", OneHotEncoder(sparse_output=False), nominal),
    ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
])
fit_table = prep.fit_transform(Xc_fit)       # the fit rows alone
val_table = prep.transform(Xc_val)
test_table = prep.transform(Xc_test)
clf = XGBClassifier(
    n_estimators=1000,
    learning_rate=0.1,
    early_stopping_rounds=50,
    random_state=42,
)
clf.fit(
    fit_table, yc_fit, eval_set=[(val_table, yc_val)], verbose=False
)
kept = clf.get_booster().num_boosted_rounds()
print(clf.best_iteration + 1, kept, clf.classes_)
proba = clf.predict_proba(test_table)[:, 1]  # the test rows, once
print(proba.dtype, np.round(proba[:3], 3))
auc = roc_auc_score(yc_test, proba)
ap = average_precision_score(yc_test, proba)
print(round(auc, 3), round(ap, 3))           # 0.612 0.299

# Below the logistic pipeline on both, 0.612 against 0.642 and 0.299
# against 0.306. One split shows this booster lost here, never that
# boosting always would.
