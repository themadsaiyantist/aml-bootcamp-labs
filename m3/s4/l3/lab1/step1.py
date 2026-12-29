import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    PrecisionRecallDisplay,
    average_precision_score,
    confusion_matrix,
    precision_recall_curve,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
X = listings[["price", "distance_km"]]
y = listings["sold_in_30_days"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
two = make_pipeline(StandardScaler(), LogisticRegression())
two.fit(X_train, y_train)
proba = two.predict_proba(X_test)[:, 1]
sold = y_test.to_numpy()
print(round(np.median(proba[sold]), 3), round(np.median(proba[~sold]), 3))
print(round(proba.min(), 3), round(proba.max(), 3))

for threshold in [0.1, 0.15, 0.2, 0.25, 0.3]:
    called = proba >= threshold
    print(
        threshold,
        called.sum(),
        round(precision_score(y_test, called), 3),
        round(recall_score(y_test, called), 3),
    )
called = proba >= 0.2
tn, fp, fn, tp = confusion_matrix(y_test, called).ravel()
precision_02 = tp / (tp + fp)  # out of the 287 called
recall_02 = tp / (tp + fn)     # out of the 126 that sold
print(tn, fp, fn, tp)
print(round(precision_02, 3), round(recall_02, 3))
print(
    round(precision_score(y_test, called), 3),
    round(recall_score(y_test, called), 3),
)
precision, recall, thresholds = precision_recall_curve(y_test, proba)
print(len(thresholds), precision[0], recall[0])
ap = average_precision_score(y_test, proba)
print(round(ap, 3), round(y_test.mean(), 3))

fig, ax = plt.subplots(figsize=(6, 5))
pr = PrecisionRecallDisplay.from_predictions(
    y_test, proba, name="price and distance", ax=ax, plot_chance_level=True
)
fig.savefig("two_columns_pr.png", dpi=150, bbox_inches="tight")
print(len(ax.lines), pr.line_.get_label())
plt.close(fig)
# 594 thresholds for 600 listings: six test listings repeat another's
# price and distance, so they share its probability and its threshold.
