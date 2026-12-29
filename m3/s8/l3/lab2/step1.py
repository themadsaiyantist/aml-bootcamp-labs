import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import KFold, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
num = ["area_sqm", "rooms", "bathrooms", "year_built", "distance_km"]
X_train, X_test, y_train, y_test = train_test_split(
    listings[num], listings["price"], test_size=0.2, random_state=42
)
folds = KFold(n_splits=5, shuffle=True, random_state=42)


def rotation():
    return make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler(), PCA()
    )


rotate = rotation().fit(X_train)
pca = rotate["pca"]
print(pd.DataFrame(pca.components_, columns=num).round(3))
print(pca.explained_variance_ratio_.round(3))
# each component's score column alone, then all five
kept = [[0], [1], [2], [3], [4], [0, 1, 2, 3, 4]]
r2 = []
for fit_pos, val_pos in folds.split(X_train):
    # the fold's own fill, scaler and PCA, from its fit rows
    fold = rotation().fit(X_train.iloc[fit_pos])
    S_fit = fold.transform(X_train.iloc[fit_pos])
    S_val = fold.transform(X_train.iloc[val_pos])
    y_fit, y_val = y_train.iloc[fit_pos], y_train.iloc[val_pos]
    row = []
    for j in kept:
        one = LinearRegression().fit(S_fit[:, j], y_fit)
        row.append(one.score(S_val[:, j], y_val))
    r2.append(row)
print(np.mean(r2, axis=0).round(3))
S_train = rotate.transform(X_train)        # five scores per row
alone = [LinearRegression().fit(S_train[:, [j]], y_train).coef_[0]
         for j in range(5)]
together = LinearRegression().fit(S_train, y_train)
print(np.round(alone))
print(together.coef_.round())
print(np.allclose(together.coef_, alone))  # True
for n in range(1, 6):
    print(n, round(pca.explained_variance_ratio_[:n].sum(), 3))
# A 90 percent rule keeps components 1 to 3, 0.935 of the variance, and
# drops the fourth, which alone scores 0.047 on the folds, above the
# second's 0.013. The price needs all five, each weight the same alone
# as together, and together they score 0.602.
