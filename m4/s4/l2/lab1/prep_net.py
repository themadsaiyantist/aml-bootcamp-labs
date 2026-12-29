import numpy as np
import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder

listings = pd.read_csv("listings.csv")
has_area = listings.dropna(subset=["area_sqm"])
train_rows, test_rows = train_test_split(has_area, test_size=0.2, random_state=42)
fit_rows, val_rows = train_test_split(train_rows, test_size=0.25, random_state=42)

numeric = ["area_sqm", "rooms", "bathrooms", "distance_km"]
text = ["neighborhood", "property_type", "condition"]
# the fit rows' statistics and categories, applied to every set
mu, sd = fit_rows[numeric].mean(), fit_rows[numeric].std(ddof=0)
enc = OneHotEncoder(sparse_output=False, handle_unknown="ignore").fit(fit_rows[text])

def prep(frame):
    scaled = ((frame[numeric] - mu) / sd).to_numpy()
    hot = enc.transform(frame[text])
    X = torch.tensor(np.hstack([scaled, hot]), dtype=torch.float32)
    y = torch.tensor(frame["price"].to_numpy() / 100_000, dtype=torch.float32)
    return X, y.unsqueeze(1)

X_fit, y_fit = prep(fit_rows)
X_val, y_val = prep(val_rows)
X_test, y_test = prep(test_rows)

if __name__ == "__main__":
    print(len(fit_rows), len(val_rows), len(test_rows))
    print(X_fit.shape, X_fit.dtype, y_fit.shape, y_fit.dtype)
    print(enc.get_feature_names_out())
