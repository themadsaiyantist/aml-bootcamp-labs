import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
three = ["year_built", "distance_km", "price"]
prep3 = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
Z3 = prep3.fit_transform(listings[three])
C3 = Z3.T @ Z3 / len(Z3)
filled3 = pd.DataFrame(prep3[0].transform(listings[three]), columns=three)
print(np.allclose(C3, filled3.corr()))  # True
print(np.round(C3, 3))
vals3, vecs3 = np.linalg.eigh(C3)
pairs = np.allclose(C3 @ vecs3, vecs3 * vals3)
at_right_angles = np.allclose(vecs3.T @ vecs3, np.eye(3))
print(np.round(vals3[::-1], 3))           # [1.339 0.984 0.677]
print(round(vals3.sum(), 6))              # 3.0
print(pairs, at_right_angles)             # True True
print(pd.Series(vecs3[:, -1], index=three).round(3))
print(round(vals3[-1] / vals3.sum(), 3))  # 0.446

# 1.339 of 3 is 0.446 of the spread, against 3.338 of 6, 0.556, for the
# six columns: three columns that barely move together leave no
# direction much longer than the others.
