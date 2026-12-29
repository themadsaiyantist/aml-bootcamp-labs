import numpy as np
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from price_models import X_fit, X_val, y_fit, y_val, fill_scale, make_prep

rng = np.random.default_rng(42)
draws = [rng.integers(0, 1800, size=1800) for _ in range(30)]
prices = y_val.to_numpy()

for k in [5, 10, 20, 50, 100]:
    knn = make_pipeline(
        make_prep(fill_scale()), KNeighborsRegressor(n_neighbors=k)
    )
    rows_of_preds = []
    for rows in draws:
        knn.fit(X_fit.iloc[rows], y_fit.iloc[rows])
        rows_of_preds.append(knn.predict(X_val))
    preds = np.array(rows_of_preds)
    first = preds[:, 0]
    errors = [
        preds.std(axis=0).mean(),
        np.abs(prices - preds.mean(axis=0)).mean(),
        np.abs(prices - preds).mean(),
        first.min(),
        first.max(),
    ]
    print(k, [round(e) for e in errors])
# A larger k averages more listings into every price, so capacity
# falls as k grows: the spread fell from 46,842 to 14,703 and the
# averaged miss rose from 66,604 to 80,546. k=5 carries the most
# variance of the five and k=100 the most bias, and one refit misses
# least at k=20, 73,515, with k=10 at 74,319.
