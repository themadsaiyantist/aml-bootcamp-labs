import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split

listings = pd.read_csv("listings.csv")
features = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms",
            "neighborhood", "property_type", "energy_rating", "condition"]
X_train, X_test, y_train, y_test = train_test_split(
    listings[features], listings["price"], test_size=0.2, random_state=42
)

year = SimpleImputer(strategy="median").set_output(transform="pandas")
year.fit(X_train[["year_built"]])
print(year.statistics_.tolist())        # [1992.0]
print(listings["year_built"].median())  # 1992.0
print(X_test["year_built"].median())    # 1991.0
filled = year.transform(X_test[["year_built"]])
before = X_test["year_built"].isna().sum()
after = filled["year_built"].isna().sum()
print(before, after)                    # 30 0
# The training rows' 1992.0 filled the 30 test gaps. Every row's median
# prints the same value, but the held-out years went into it, so it is
# computed partly from the held-out rows and only lands on 1992.0.
rating = SimpleImputer(strategy="most_frequent", add_indicator=True)
rating.set_output(transform="pandas")
marked = rating.fit_transform(X_train[["energy_rating"]])
print(marked.columns.tolist())
print(rating.statistics_.tolist())  # ['C']
flag = marked["missingindicator_energy_rating"]
print(flag.sum())                   # 215
no_rating = X_train["energy_rating"].isna()
print(X_train.groupby(no_rating)["year_built"].median())
# The listings with no rating were built in 1985 at the median, against
# 1993 for the rest. The fill writes C into all 215, and only the
# indicator still tells the model which listings had no rating.
