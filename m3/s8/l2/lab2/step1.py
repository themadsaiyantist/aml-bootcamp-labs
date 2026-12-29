import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
four = ["area_sqm", "rooms", "bathrooms", "price"]
prep4 = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
Z4 = prep4.fit_transform(listings[four])
vals4, vecs4 = np.linalg.eigh(Z4.T @ Z4 / len(Z4))
pca4 = PCA().fit(Z4)
comps4 = pca4.components_
order4 = vecs4[:, ::-1].T           # largest first, as rows
print(np.allclose(comps4, order4))  # False
# True
print(np.allclose(np.abs(comps4), np.abs(order4)))
print(np.round(comps4[0], 3))       # [0.524 0.529 0.489 0.454]
print(np.round(order4[0], 3))       # [-0.524 -0.529 -0.489 -0.454]
# [0.812 0.114 0.053 0.022]
print(np.round(pca4.explained_variance_ratio_, 3))
# True
print(np.allclose(comps4 @ comps4.T, np.eye(4)))
scores4 = pca4.transform(Z4)
before = np.linalg.norm(Z4, axis=1)
after = np.linalg.norm(scores4, axis=1)
print(np.allclose(before, after))   # True
one = PCA(n_components=1).fit(Z4)
kept1 = one.explained_variance_ratio_.sum()
rebuilt4 = one.inverse_transform(one.transform(Z4))
mse4 = ((Z4 - rebuilt4) ** 2).mean()
print(round(kept1, 4))  # 0.8116
print(round(mse4, 4))   # 0.1884
per_col4 = 1 - ((Z4 - rebuilt4) ** 2).mean(axis=0)
print(pd.Series(per_col4, index=four).round(3))
by_hand = Z4[2] @ one.components_[0]
print(round(by_hand, 3))                    # 2.235
print(np.round(one.transform(Z4[[2]]), 3))  # [[2.235]]
back = prep4[-1].inverse_transform(rebuilt4[[2]])[0]
listed = listings[four].iloc[2]
print(pd.DataFrame({"listed": listed, "rebuilt": back}).round(1))
raw4 = prep4[0].transform(listings[four])
raw_one = PCA(n_components=1).fit(raw4)
print(np.round(raw_one.components_[0], 3))  # [0. 0. 0. 1.]
# [1.]
print(np.round(raw_one.explained_variance_ratio_, 3))
