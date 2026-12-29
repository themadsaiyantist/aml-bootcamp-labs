import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    precision_recall_curve,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sold_split import X_test, X_train, make_prep, y_test, y_train

X_fit, X_val, y_fit, y_val = train_test_split(
    X_train, y_train, test_size=0.25, random_state=42, stratify=y_train
)


def pairs_auc(truth, proba):
    sold_p, unsold_p = proba[truth], proba[~truth]
    higher = sold_p[:, np.newaxis] > unsold_p[np.newaxis, :]
    tied = sold_p[:, np.newaxis] == unsold_p[np.newaxis, :]
    return (higher.sum() + 0.5 * tied.sum()) / higher.size


truth = y_val.to_numpy()
val_probas = {}
for name, weight in [("plain", None), ("weighted", "balanced")]:
    pipe = make_pipeline(make_prep(), LogisticRegression(class_weight=weight))
    pipe.fit(X_fit, y_fit)
    val_probas[name] = pipe.predict_proba(X_val)[:, 1]
    auc = roc_auc_score(y_val, val_probas[name])
    by_pairs = pairs_auc(truth, val_probas[name])
    mean = val_probas[name].mean()
    print(name, round(auc, 3), round(by_pairs, 3), round(mean, 3))
print(round(y_val.mean(), 3))
plain_val = val_probas["plain"]
precision, recall, thresholds = precision_recall_curve(y_val, plain_val)
meets = precision[:-1] >= 0.35    # one entry per threshold
chosen = thresholds[meets].min()  # the lowest features the most
featured = plain_val >= chosen
print(round(chosen, 4), featured.sum())
print(round(precision_score(y_val, featured), 3))

model = make_pipeline(make_prep(), LogisticRegression())
model.fit(X_train, y_train)
on_test = model.predict_proba(X_test)[:, 1] >= chosen
print(on_test.sum())
print(round(precision_score(y_test, on_test), 3))
print(round(recall_score(y_test, on_test), 3))
print((val_probas["weighted"] >= chosen).sum())
# The weighted model's validation probabilities average 0.468, not
# 0.207, so 0.3821 sits low among them: 425 of 600 listings clear it.
