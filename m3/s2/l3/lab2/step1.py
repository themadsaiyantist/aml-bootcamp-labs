import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder

listings = pd.read_csv("listings.csv")
# only the columns the groups and the remainder need
columns = ["area_sqm", "year_built", "neighborhood", "property_type",
           "condition", "distance_km"]
X_train, X_test, y_train, y_test = train_test_split(
    listings[columns], listings["price"], test_size=0.2, random_state=42
)
levels = ["poor", "fair", "good", "excellent"]
prep = ColumnTransformer([
    ("gaps", SimpleImputer(strategy="median", add_indicator=True),
     ["area_sqm", "year_built"]),
    ("cat", OneHotEncoder(sparse_output=False),
     ["neighborhood", "property_type"]),
    ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
], remainder="passthrough")
pipe = make_pipeline(prep, LinearRegression())
print([name for name, step in pipe.steps])

pipe.fit(X_train, y_train)
names = pipe["columntransformer"].get_feature_names_out()
print(len(names), names[0], names[-1])
predicted = pipe.predict(X_test)
mae = mean_absolute_error(y_test, predicted)
print(f"{mae:,.0f}", round(r2_score(y_test, predicted), 3))
gaps = pipe["columntransformer"].named_transformers_["gaps"]
print(gaps.statistics_.tolist())   # [89.7, 1992.0]
half = X_train.iloc[1200:]
pipe.fit(half, y_train.iloc[1200:])
refit = pipe["columntransformer"].named_transformers_["gaps"]
print(refit.statistics_.tolist())  # [88.25, 1992.0]
print(half[["area_sqm", "year_built"]].median().tolist())
pipe.fit(X_train, y_train)
again = pipe["columntransformer"].named_transformers_["gaps"]
print(again.statistics_.tolist())  # [89.7, 1992.0]

try:
    pipe.predict(X_test.drop(columns=["distance_km"]))
except ValueError as err:
    print(err)
