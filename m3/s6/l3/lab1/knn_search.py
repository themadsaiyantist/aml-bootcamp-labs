import pandas as pd
from sklearn.model_selection import GridSearchCV, KFold, cross_val_score
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from price_models import (
    X_test, X_train, y_test, y_train, fill_scale, make_prep,
)

folds = KFold(n_splits=5, shuffle=True, random_state=42)
knn = make_pipeline(make_prep(fill_scale()), KNeighborsRegressor())
print([name for name in knn.get_params() if "n_neighbors" in name])

grid = {"kneighborsregressor__n_neighbors": [1, 2, 5, 10, 20, 50, 100]}
search = GridSearchCV(knn, grid, cv=folds).fit(X_train, y_train)
short = {
    "param_kneighborsregressor__n_neighbors": "k",
    "mean_test_score": "mean",
    "std_test_score": "std",
    "rank_test_score": "rank",
}
table = pd.DataFrame(search.cv_results_)[list(short)].rename(columns=short)
print(table.sort_values("rank").round(3))
print(search.best_params_, round(search.best_score_, 3))
best_k = search.best_params_["kneighborsregressor__n_neighbors"]
winner = make_pipeline(
    make_prep(fill_scale()), KNeighborsRegressor(n_neighbors=best_k)
)
by_hand = cross_val_score(winner, X_train, y_train, cv=folds)
print(by_hand.mean() == search.best_score_)  # True
# 2400, every training row, where each fold model kept 1,920
print(search.best_estimator_[-1].n_samples_fit_)
# 0.702
print(round(search.score(X_test, y_test), 3))
# The folds chose k=10, as Lesson 3.5.1's validation rows did. 10, 20
# and 5 lie within 0.009 of each other while each spreads by about
# 0.04 across the folds: the folds rank them and cannot tell them apart.
