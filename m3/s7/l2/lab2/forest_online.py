import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import make_pipeline
from price_models import X_test, X_train, y_test, y_train, fill, make_prep

linear = make_pipeline(make_prep(fill()), LinearRegression())
forest = make_pipeline(
    make_prep("passthrough"),
    RandomForestRegressor(max_features=0.5, random_state=42),
)
prices = y_test.to_numpy()
lin = np.abs(prices - linear.fit(X_train, y_train).predict(X_test))
fst = np.abs(prices - forest.fit(X_train, y_train).predict(X_test))
print(f"{lin.mean() - fst.mean():,.0f}")

rng = np.random.default_rng(42)
assigned = []
for _ in range(2000):
    order = rng.permutation(600)  # 300 listings a side
    assigned.append(lin[order[:300]].mean() - fst[order[300:]].mean())
print(600, round((np.array(assigned) < 0).mean(), 3))
for n_listings in [2400, 9600, 38400]:
    diffs = []
    for _ in range(2000):
        # positions drawn with replacement, half per model
        drawn = rng.integers(0, 600, size=n_listings)
        half = n_listings // 2
        diffs.append(lin[drawn[:half]].mean() - fst[drawn[half:]].mean())
    print(n_listings, round((np.array(diffs) < 0).mean(), 3))

hoods = X_test["neighborhood"]
table = pd.DataFrame({"linear": lin, "forest": fst}, index=X_test.index)
by_hood = table.groupby(hoods).mean()
# value_counts lines up with by_hood by neighborhood name
by_hood["listings"] = hoods.value_counts()
print(by_hood.round().astype(int))
print(list(by_hood.index[by_hood["forest"] > by_hood["linear"]]))
# half Downtown and half Riverside, so a plain mean of the two rows
launch = by_hood.loc[["Downtown", "Riverside"], ["linear", "forest"]].mean()
print(launch.round().astype(int).to_dict())
print(round(launch["linear"] - launch["forest"]))

# each neighborhood's gains resampled on their own, then half each
gain = lin - fst
boot = np.random.default_rng(42)  # a generator of its own
halves = []
for hood in ["Downtown", "Riverside"]:
    hood_gain = gain[(hoods == hood).to_numpy()]
    picks = boot.integers(0, len(hood_gain), size=(2000, len(hood_gain)))
    halves.append(hood_gain[picks].mean(axis=1))
print(np.percentile((halves[0] + halves[1]) / 2, [2.5, 97.5]).round())
