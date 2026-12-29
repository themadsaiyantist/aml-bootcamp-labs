import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from prep_net import fit_rows, val_rows, X_fit, X_val

ratings = sorted(fit_rows["energy_rating"].dropna().unique())
print(ratings, fit_rows[["year_built", "energy_rating"]].isna().sum().tolist())

def wider(frame, X):
    year = frame["year_built"].to_numpy(dtype=float)
    listed = pd.to_datetime(frame["listing_date"]).dt.year.to_numpy(dtype=float)
    rating = frame["energy_rating"].map({r: i for i, r in enumerate(ratings)}).to_numpy(dtype=float)
    return np.column_stack([X.numpy(), year, listed, rating])

runs = [
    ("defaults, 18", {}, X_fit.numpy(), X_val.numpy()),
    ("depth 2, 18", {"max_depth": 2, "max_iter": 500}, X_fit.numpy(), X_val.numpy()),
    ("depth 2, 21", {"max_depth": 2, "max_iter": 500}, wider(fit_rows, X_fit), wider(val_rows, X_val)),
]
for name, settings, A, B in runs:
    booster = HistGradientBoostingRegressor(random_state=42, **settings).fit(A, fit_rows["price"])
    pred = booster.predict(B)
    print(name, A.shape[1], round(mean_absolute_error(val_rows["price"], pred)), round(r2_score(val_rows["price"], pred), 3))
