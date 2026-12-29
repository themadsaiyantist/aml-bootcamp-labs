import pandas as pd
from scipy.stats import randint
from sklearn.model_selection import KFold, RandomizedSearchCV
from price_models import X_test, X_train, y_test, y_train, make_tree

folds = KFold(n_splits=5, shuffle=True, random_state=42)
space = {
    "decisiontreeregressor__max_depth": randint(3, 26),
    "decisiontreeregressor__min_samples_leaf": randint(1, 51),
}
search = RandomizedSearchCV(
    make_tree(), space, n_iter=20, cv=folds, random_state=42
).fit(X_train, y_train)
short = {
    "param_decisiontreeregressor__max_depth": "depth",
    "param_decisiontreeregressor__min_samples_leaf": "leaf",
    "mean_test_score": "mean",
    "std_test_score": "std",
}
table = pd.DataFrame(search.cv_results_)[list(short)].rename(columns=short)
# [12, 17]
print(table[["depth", "leaf"]].nunique().tolist())
print(table.sort_values("mean", ascending=False).head(4).round(3))
print(search.best_params_)
best_cv = search.best_score_
test_r2 = search.score(X_test, y_test)
print(round(best_cv, 3), round(test_r2, 3), round(best_cv - test_r2, 3))
# 20 draws tried 12 depths and 17 leaf sizes, against the grid's 5 and
# 4, and chose depth 25 at 11 per leaf: 0.733 on the folds and 0.681 on
# the test rows. The grid's winner scored 0.734 and 0.682, so both
# searches reported about 0.05 more than their test rows gave.
