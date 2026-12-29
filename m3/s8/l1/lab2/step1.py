import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
cols = ["area_sqm", "rooms", "bathrooms", "year_built", "distance_km", "price"]
try:
    KMeans(n_clusters=4, random_state=42).fit(listings[cols])
except ValueError as err:
    print(str(err).splitlines()[0])       # Input X contains NaN.

pipe = make_pipeline(
    SimpleImputer(strategy="median"),
    StandardScaler(),
    KMeans(n_clusters=4, random_state=42, n_init=10, tol=1e-6),
)
clusters = pipe.fit_predict(listings[cols])
print(np.bincount(clusters))              # [1015  418  899  668]
print(round(pipe["kmeans"].inertia_, 1))  # 7742.8
in_units = pipe["standardscaler"].inverse_transform(
    pipe["kmeans"].cluster_centers_
)
centers = pd.DataFrame(in_units, columns=cols)
centers["price"] = centers["price"].round().astype(int)
print(centers.round(1))
filled = pipe["simpleimputer"].transform(listings[cols])
means = pd.DataFrame(filled, columns=cols).groupby(clusters).mean()
print(np.allclose(means, in_units))  # True
print(pd.crosstab(clusters, listings["condition"], rownames=["cluster"]))
Z = pipe[:-1].transform(listings[cols])  # filled, then scaled
base = KMeans(n_clusters=1, random_state=42).fit(Z).inertia_
print(round(base, 3), Z.shape[0] * Z.shape[1])
for k in range(1, 7):
    fitted = KMeans(n_clusters=k, random_state=42, n_init=10).fit(Z)
    print(k, round(fitted.inertia_ / base, 3))

unscaled = make_pipeline(
    SimpleImputer(strategy="median"),
    KMeans(n_clusters=4, random_state=42, n_init=10, tol=1e-6),
)
raw = unscaled.fit_predict(listings[cols])
print(listings.groupby(raw)["price"].agg(["min", "max", "size"]))
# Every scaled cluster holds listings in all four conditions, from 32
# to 416 of them, so no cluster is a condition. The unscaled clusters
# are four price bands, 60,000 to 291,000, 292,000 to 475,000, 476,000
# to 743,000 and 747,000 to 1,930,000: they describe the price alone.
