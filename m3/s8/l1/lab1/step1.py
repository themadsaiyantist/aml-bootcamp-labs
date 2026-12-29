import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
size_price = ["area_sqm", "rooms", "bathrooms", "price"]
prep = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
S = prep.fit_transform(listings[size_price])

plain = KMeans(n_clusters=3, random_state=42).fit(S)
priced = KMeans(n_clusters=3, random_state=42).fit(S, listings["price"])
# True, the target was never read
print(np.array_equal(plain.labels_, priced.labels_))
def assign(S, centers):
    gaps = S[:, np.newaxis, :] - centers[np.newaxis, :, :]
    return np.linalg.norm(gaps, axis=2).argmin(axis=1)


def move(S, labels, k):
    return np.array([S[labels == j].mean(axis=0) for j in range(k)])


centers = S[:3]               # listings 0, 1 and 2
labels = np.full(len(S), -1)  # a label no center has
history = []                  # inertia after every move
rounds = 0
while True:
    rounds += 1
    nearest = assign(S, centers)
    if np.array_equal(nearest, labels):
        break                 # no listing changed cluster
    labels = nearest
    centers = move(S, labels, 3)
    history.append(((S - centers[labels]) ** 2).sum())
print(rounds, round(history[0], 1), round(history[-1], 1))
# never rising means the list is already sorted from largest down
print(history == sorted(history, reverse=True))
print(np.bincount(labels))
for tol in [1e-4, 1e-6]:           # the default, then smaller
    fit = KMeans(n_clusters=3, init=S[:3], n_init=1, tol=tol).fit(S)
    agree = (fit.labels_ == labels).sum()
    own = move(S, fit.labels_, 3)  # its own clusters' means
    is_mean = np.allclose(own, fit.cluster_centers_)
    print(round(fit.inertia_, 1), fit.n_iter_, agree, is_mean)
# tol=1e-6 stopped where the loop did, after 15 rounds, every center
# its cluster's mean. The default stopped after 11, once its centers
# moved less than its tolerance, and never moved them again.
