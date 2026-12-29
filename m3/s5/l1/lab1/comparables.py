import pandas as pd
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.tree import DecisionTreeRegressor, export_text
from price_models import X_train, y_train, fill, fill_scale, make_prep

seller = pd.DataFrame({
    "area_sqm": [95.0], "year_built": [2004.0], "distance_km": [3.2],
    "rooms": [3], "bathrooms": [2], "neighborhood": ["Hillcrest"],
    "property_type": ["townhouse"], "energy_rating": ["C"],
    "condition": ["good"],
})
for name, step in [("scaled", fill_scale()), ("raw", fill())]:
    knn = make_pipeline(make_prep(step), KNeighborsRegressor(n_neighbors=10))
    knn.fit(X_train, y_train)
    dist, pos = knn[-1].kneighbors(knn[:-1].transform(seller))
    near = X_train.iloc[pos[0]]
    print(name, round(knn.predict(seller)[0]), y_train.iloc[pos[0]].mean())
    print(near["area_sqm"].min(), near["area_sqm"].max())
    print(near["year_built"].min(), near["year_built"].max())
    same_hood = (near["neighborhood"] == "Hillcrest").sum()
    same_type = (near["property_type"] == "townhouse").sum()
    print(same_hood, same_type)
# Raw, area and year chose the neighbors: all 10 sit within 4 square
# meters and 4 years of the seller, and only 2 are townhouses.
stump = DecisionTreeRegressor(max_depth=1, random_state=42)
stump.fit(X_train[["year_built"]], y_train)
print(export_text(stump, feature_names=["year_built"]), end="")
year = X_train["year_built"]
no_year = year.isna()
gap_price = stump.predict(X_train.loc[no_year, ["year_built"]])[0]
print(no_year.sum(), round(gap_price, 2))
older = year <= 1970.5
print(older.sum(), round(y_train[older].mean(), 2))
print((~older).sum(), round(y_train[~older].mean(), 2))


def sse(prices):
    return ((prices - prices.mean()) ** 2).sum()


after = sse(y_train[older]) + sse(y_train[~older])
print(f"{sse(y_train):.4e} {after:.4e}")
# The year's best question leaves 8.9454e+13 of 9.2019e+13. Area's
# first question in the Theory left 5.9152e+13, far less.
