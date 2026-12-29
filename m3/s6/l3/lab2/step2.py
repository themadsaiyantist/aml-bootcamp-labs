from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score
from sklearn.model_selection import StratifiedKFold, TunedThresholdClassifierCV
from sklearn.pipeline import make_pipeline
from sold_split import X_test, X_train, make_prep, y_test, y_train

folds = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
tuned = TunedThresholdClassifierCV(
    make_pipeline(make_prep(), LogisticRegression(C=10.0)),
    scoring="f1",
    cv=folds,
)
tuned.fit(X_train, y_train)
print(round(tuned.best_threshold_, 4), round(tuned.best_score_, 3))
called = tuned.predict(X_test)
print(
    called.sum(),
    round(precision_score(y_test, called), 3),
    round(recall_score(y_test, called), 3),
    round(f1_score(y_test, called), 3),
)
# F1 charges a missed fast sale and a wasted alert alike, so it stops
# calling at 0.2599, where the cost, which charges a miss five times an
# alert, kept calling down to 0.1756: 179 test alerts against 330.
