from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder
from sold_split import (
    X_train, levels, make_prep, nominal, numeric, y_train,
)

strat = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
# Lesson 3.5.2's forest: the numbers passed through, gaps included
forest_prep = ColumnTransformer([
    ("num", "passthrough", numeric),
    ("cat", OneHotEncoder(sparse_output=False), nominal),
    ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
])
models = {
    "logistic": make_pipeline(make_prep(), LogisticRegression()),
    "forest": make_pipeline(
        forest_prep, RandomForestClassifier(random_state=42)
    ),
}
runs = {}
for name, model in models.items():
    runs[name] = cross_validate(
        model, X_train, y_train, cv=strat,
        scoring=["average_precision", "roc_auc"],
        return_estimator=True,
    )
for metric in ["test_average_precision", "test_roc_auc"]:
    lead = runs["logistic"][metric] - runs["forest"][metric]
    print(runs["logistic"][metric].round(3))
    print(runs["forest"][metric].round(3))
    print(lead.round(3), (lead > 0).sum())
price = X_train["price"]
pairs = zip(runs["logistic"]["estimator"], strat.split(X_train, y_train))
for model, (fit_pos, val_pos) in pairs:
    # the scaler after the imputer, the price its sixth column
    scaler = model[0].named_transformers_["num"][-1]
    print(
        round(scaler.mean_[5]),
        round(price.iloc[fit_pos].mean()),
        round(price.iloc[val_pos].mean()),
    )
# Each fold's scaler learned the mean price of exactly its own 1,920
# fit rows, and none learned its validation rows' mean.
