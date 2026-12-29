import matplotlib.pyplot as plt
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler

listings = pd.read_csv("listings.csv")
numeric = ["area_sqm", "year_built", "distance_km", "rooms", "bathrooms", "price"]
nominal = ["neighborhood", "property_type", "energy_rating"]
levels = ["poor", "fair", "good", "excellent"]
X = listings[numeric + nominal + ["condition"]]
y = listings["sold_in_30_days"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
numeric_steps = make_pipeline(
    SimpleImputer(strategy="median", add_indicator=True), StandardScaler()
)
prep = ColumnTransformer([
    ("num", numeric_steps, numeric),
    ("cat", OneHotEncoder(sparse_output=False), nominal),
    ("cond", OrdinalEncoder(categories=[levels]), ["condition"]),
])
model = make_pipeline(prep, LogisticRegression()).fit(X_train, y_train)
baseline = DummyClassifier().fit(X_train, y_train)

# one row per test listing: its neighborhood, the truth, both guesses
check = X_test[["neighborhood"]].assign(
    sold=y_test,
    called=model.predict(X_test),
    base=baseline.predict(X_test),
)
check["model_right"] = check["called"] == check["sold"]
check["base_right"] = check["base"] == check["sold"]
table = check.groupby("neighborhood").agg(
    listings=("sold", "size"),
    sold_share=("sold", "mean"),
    called_fast=("called", "sum"),
    model_acc=("model_right", "mean"),
    base_acc=("base_right", "mean"),
)
print(table.round(3))
# Each baseline accuracy is the share of the neighborhood's listings that
# did not sell within 30 days, from 0.752 in Riverside to 0.868 in
# Southgate. The model calls at most one listing per neighborhood a fast
# sale, so its accuracy lands within one listing of the baseline's.
down = check[check["neighborhood"] == "Downtown"]
down_matrix = confusion_matrix(down["sold"], down["called"])
print(down_matrix)
tn, fp, fn, tp = down_matrix.ravel()
print(round((tn + tp) / len(down), 3))  # 0.752, as in the table

fig, ax = plt.subplots(figsize=(5, 4))
shown = ConfusionMatrixDisplay.from_predictions(
    down["sold"], down["called"], ax=ax
)
ax.set_title("Downtown, test listings")
fig.savefig("downtown_confusion.png", dpi=150, bbox_inches="tight")
print(ax.get_title())
print(shown.confusion_matrix.tolist())
print([t.get_text() for t in shown.text_.ravel()])
plt.close(fig)
