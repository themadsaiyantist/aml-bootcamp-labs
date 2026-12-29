import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.tree import DecisionTreeRegressor

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
X = listings[numeric + nominal + ["condition"]]
y = listings["price"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
# a quarter of the 2,400 training rows held back to validate on
X_fit, X_val, y_fit, y_val = train_test_split(
    X_train, y_train, test_size=0.25, random_state=42
)


def make_prep(num_step, cats=True):
    # cats=False drops the one-hot columns
    cat_step = OneHotEncoder(sparse_output=False) if cats else "drop"
    return ColumnTransformer([
        ("num", num_step, numeric),
        ("cat", cat_step, nominal),
        ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
    ])


def fill():
    return SimpleImputer(strategy="median", add_indicator=True)


def fill_scale():
    return make_pipeline(fill(), StandardScaler())


def make_tree(max_depth=None, min_samples_leaf=1, num_step="passthrough"):
    tree = DecisionTreeRegressor(
        max_depth=max_depth, min_samples_leaf=min_samples_leaf, random_state=42
    )
    return make_pipeline(make_prep(num_step), tree)
