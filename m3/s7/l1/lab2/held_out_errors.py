import numpy as np
from sklearn.ensemble import (
    HistGradientBoostingRegressor,
    RandomForestRegressor,
)
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from price_models import X_test, X_train, fill, make_prep, y_test, y_train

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
errors = {}
for name, model in models.items():
    model.fit(X_train, y_train)  # once, on the 2,400 rows
    # one absolute error per test listing, in the test rows' order
    errors[name] = np.abs(y_test.to_numpy() - model.predict(X_test))
