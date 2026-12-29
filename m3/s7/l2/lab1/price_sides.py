import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from price_models import X_test, X_train, y_test, y_train, fill, make_prep

models = {
    "linear": make_pipeline(make_prep(fill()), LinearRegression()),
    "forest": make_pipeline(
        make_prep("passthrough"),
        RandomForestRegressor(max_features=0.5, random_state=42),
    ),
    "boosting": make_pipeline(
        make_prep("passthrough"),
        HistGradientBoostingRegressor(random_state=42),
    ),
}
prices = y_test.to_numpy()
counts = {}
for name, model in models.items():
    predicted = model.fit(X_train, y_train).predict(X_test)
    off = (predicted - prices) / prices  # signed, below 0 too low
    counts[name] = np.array([
        (off < -0.10).sum(),             # more than 10 percent low
        (np.abs(off) <= 0.10).sum(),     # within 10 percent
        (off > 0.10).sum(),              # more than 10 percent high
    ])
    mae = np.abs(predicted - prices).mean()
    print(name, f"{mae:,.0f}", counts[name])
print(counts["forest"] - counts["linear"])
print(counts["boosting"] - counts["linear"])

# The forest's lower MAE took 14 off the too-low count and put 15 on
# the too-high count, with one listing fewer within 10 percent.
