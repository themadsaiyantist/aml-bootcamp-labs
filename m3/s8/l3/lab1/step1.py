import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import adjusted_rand_score, silhouette_samples, silhouette_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
cols = ["area_sqm", "rooms", "bathrooms", "year_built", "distance_km", "price"]


def standardized(columns):
    prep = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
    return prep.fit_transform(listings[columns])


Z = standardized(cols)
Z5 = standardized(cols[:-1])  # the five without the price


def lowest_agreement(table, k, n_init, tol):
    labels = []
    for seed in range(10):
        km = KMeans(n_clusters=k, n_init=n_init, tol=tol, random_state=seed)
        labels.append(km.fit(table).labels_)
    scores = [adjusted_rand_score(labels[0], other) for other in labels[1:]]
    return round(min(scores), 3)


stable = {}
for k in range(2, 7):
    stable[k] = lowest_agreement(Z5, k, 10, 1e-6)
    print(k, lowest_agreement(Z5, k, "auto", 1e-4), stable[k])
def settled(k):
    return KMeans(n_clusters=k, n_init=10, tol=1e-6, random_state=42)


sil = {}
for k in range(2, 9):
    sil[k] = round(silhouette_score(Z5, settled(k).fit(Z5).labels_), 3)
print(sil)

# the rule, fixed before either loop ran
held = [k for k in stable if stable[k] >= 0.95]
chosen = max(held, key=sil.get)
print(held, chosen)     # [2, 3, 4, 5, 6] 2
groups = settled(chosen).fit(Z5).labels_
print(pd.Series(groups).value_counts().sort_index().tolist())
negative = silhouette_samples(Z5, groups) < 0
print(negative.sum())   # 16
six = settled(chosen).fit(Z).labels_
agree = adjusted_rand_score(six, groups)
print(round(agree, 3))  # 0.832
# Every k from 2 to 6 held at ten tight starts, so the silhouette
# chose: two groups, 0.345, in five columns' distances, where the
# six-column 0.347 was measured in six, on a grouping that agrees at
# only 0.832.
