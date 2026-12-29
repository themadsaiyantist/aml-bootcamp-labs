import numpy as np
from sklearn.model_selection import KFold, cross_val_score
from price_models import X_train, y_train, make_tree

kfold = KFold(n_splits=5, shuffle=True, random_state=42)
trees = {
    "leaf 5": make_tree(min_samples_leaf=5),
    "depth 5": make_tree(max_depth=5),
}
for name, tree in trees.items():
    s = cross_val_score(tree, X_train, y_train, cv=kfold)
    print(name, s.round(3), round(s.mean(), 3), round(s.std(), 3))

ten = KFold(n_splits=10, shuffle=True, random_state=42)
times = np.zeros(len(X_train), dtype=int)
sizes = []
for fit_pos, val_pos in ten.split(X_train):
    sizes.append(len(val_pos))
    times[val_pos] += 1
print(sizes)
print(np.bincount(times))  # [   0 2400]
# the listings with no area sort last
order = X_train["area_sqm"].sort_values().index
X_area, y_area = X_train.loc[order], y_train.loc[order]
leaf = trees["leaf 5"]
print(cross_val_score(leaf, X_area, y_area, cv=5).round(3))
print(cross_val_score(leaf, X_area, y_area, cv=kfold).round(3))
for fit_pos, val_pos in KFold(n_splits=5).split(X_area):
    fold_area = X_area["area_sqm"].iloc[val_pos]
    print(fold_area.min(), fold_area.max(), fold_area.isna().sum())
# Each integer fold is one fifth of the listings by area, the last
# also holding the 90 with no area, and its tree was fitted on the
# other fifths, so each fold tested the tree on a stretch of areas
# its fit rows held none of, apart from any area two folds share,
# not on listings drawn the way new ones arrive.
