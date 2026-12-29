import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

listings = pd.read_csv("listings.csv")
features = ["area_sqm", "year_built"]

try:
    LinearRegression().fit(listings[features], listings["price"])
except ValueError as err:
    print(str(err).splitlines()[0])  # Input X contains NaN.

both = listings.dropna(subset=features)
print(len(both))                     # 2739

model = LinearRegression().fit(both[features], both["price"])
print(np.round(model.coef_))         # [3240.  936.]
print(round(model.intercept_))       # -1803629

ones = np.ones(len(both))
design = np.column_stack([ones, both["area_sqm"], both["year_built"]])
w, ssr, rank, sv = np.linalg.lstsq(design, both["price"])
fitted = np.array([model.intercept_, model.coef_[0], model.coef_[1]])
print(np.allclose(w, fitted))        # True

# -1803629 prices a listing of zero area built in year 0, which no
# listing is. A real year, 1990 for one, adds 936 times 1990, about
# 1.86 million, back through the year weight.
new = pd.DataFrame({"area_sqm": [95.0, 140.0], "year_built": [1985.0, 2018.0]})
print(np.round(model.predict(new)))  # [361856. 538525.]

reordered = new[["year_built", "area_sqm"]]
try:
    model.predict(reordered)
except ValueError as err:
    print(err)
print(np.round(model.predict(reordered[model.feature_names_in_])))
