import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline

listings = pd.read_csv("listings.csv")
rng = np.random.default_rng(42)
vendor = [f"noise_{i}" for i in range(100)]
noise = pd.DataFrame(
    rng.normal(0, 1, size=(len(listings), 100)), columns=vendor
)
table = pd.concat([listings, noise], axis=1)
train, test = train_test_split(table, test_size=0.2, random_state=42)
fit_rows, val_rows = train_test_split(
    train, test_size=0.25, random_state=42
)


def val_r2(rows, columns):
    model = make_pipeline(SimpleImputer(strategy="median"), LinearRegression())
    model.fit(rows[columns], rows["price"])
    return model.score(val_rows[columns], val_rows["price"])


real = ["area_sqm", "distance_km"]
for n in [400, 800, 1200, 1600]:
    rows = fit_rows.sample(n=n, random_state=42)
    plain = val_r2(rows, real)
    offered = val_r2(rows, real + vendor)
    print(n, round(plain, 3), round(offered, 3), round(plain - offered, 3))
# the cost falls from 0.134 on 400 rows to 0.069 on 800, and stays
# under 0.05 from 1,200 rows on, 0.037 there and 0.031 on 1,600
has_area = fit_rows.dropna(subset=["area_sqm"])
# whole square feet
sqft = np.round(10.7639 * has_area["area_sqm"])
site = has_area.assign(area_sqft=sqft)
both = ["area_sqm", "area_sqft"]
design = np.column_stack([np.ones(len(site)), site[both]])
print(np.linalg.matrix_rank(design))
print(f"{np.linalg.cond(design):.4e}")
print(round(site["area_sqm"].corr(site["area_sqft"]), 6))

pair_w, per_sqm, alone = [], [], []
for seed in range(10):
    halves = train_test_split(site, test_size=0.5, random_state=seed)
    for half in halves:
        w = LinearRegression().fit(half[both], half["price"]).coef_
        pair_w.append(w)
        per_sqm.append(w[0] + 10.7639 * w[1])
        solo = LinearRegression().fit(half[["area_sqm"]], half["price"])
        alone.append(solo.coef_[0])
print(pd.DataFrame(pair_w, columns=both).agg(["min", "max"]).round(1))
print(round(min(per_sqm)), round(max(per_sqm)))
print(round(min(alone)), round(max(alone)))
# drop area_sqft: the pair adds per square meter what area alone
# does, 3,129 to 3,415 against 3,130 to 3,414, while the square-meter
# weight swings by hundreds of thousands and the square-foot weight by
# tens of thousands, each taking both signs
