import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

listings = pd.read_csv("listings.csv").dropna(subset=["area_sqm"])
sample = listings.sample(n=200, random_state=42)

for stratify in (None, sample["neighborhood"]):
    train_rows, test_rows = train_test_split(
        sample, test_size=0.2, random_state=42, stratify=stratify
    )
    shares = pd.DataFrame({
        "train": train_rows["neighborhood"].value_counts(normalize=True),
        "test": test_rows["neighborhood"].value_counts(normalize=True),
    })
    print(shares.round(3))
band = pd.qcut(sample["price"], q=4, labels=["q1", "q2", "q3", "q4"])
features = ["area_sqm", "distance_km"]
for stratify in (None, band):
    maes = []
    for seed in range(20):
        train_rows, test_rows = train_test_split(
            sample, test_size=0.2, random_state=seed, stratify=stratify
        )
        model = LinearRegression().fit(
            train_rows[features], train_rows["price"]
        )
        predicted = model.predict(test_rows[features])
        maes.append(round(np.abs(test_rows["price"] - predicted).mean()))
    print(min(maes), max(maes))
# Stratifying did not narrow the spread. The band decides how many
# listings of each quarter are held out, never which ones, and
# which ones moves the error.
