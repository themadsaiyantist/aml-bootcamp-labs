import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms", "price"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
X = listings[numeric + nominal + ["condition"]]
y = listings["sold_in_30_days"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
# a quarter of the training rows, 20 percent of the table, to choose on
X_fit, X_val, y_fit, y_val = train_test_split(
    X_train, y_train, test_size=0.25, random_state=42, stratify=y_train
)


def make_model(num_cols):
    numeric_steps = make_pipeline(
        SimpleImputer(strategy="median", add_indicator=True), StandardScaler()
    )
    prep = ColumnTransformer([
        ("num", numeric_steps, num_cols),
        ("cat", OneHotEncoder(sparse_output=False), nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ])
    return make_pipeline(prep, LogisticRegression())


no_price = [col for col in numeric if col != "price"]
pipes = {"with price": make_model(numeric), "without price": make_model(no_price)}
val_pred = {}
for name, pipe in pipes.items():
    guess = pipe.fit(X_fit, y_fit).predict(X_val)
    val_pred[name] = guess
    p = precision_score(y_val, guess, zero_division=np.nan)
    r = recall_score(y_val, guess)
    f = f1_score(y_val, guess)
    print(name, guess.sum(), round(p, 3), round(r, 3), round(f, 3))
    print(confusion_matrix(y_val, guess))
report = classification_report(
    y_val, val_pred["without price"], digits=3, zero_division=np.nan
)
print(report)
# written before the scores below are printed
questions = {"seller alert": recall_score, "featured slot": precision_score}
for question, metric in questions.items():
    for name, guess in val_pred.items():
        value = metric(y_val, guess, zero_division=np.nan)
        print(question, name, round(value, 3))
# Neither pipeline found one of the 125 fast sales on these rows, so
# the alert's recall is 0.0 for both and cannot rank them. The slots'
# precision sets one wrong pick, 0.0, against no pick at all, nan, and
# cannot rank them either. At a threshold of 0.5, these rows cannot say
# whether the price should stay.
