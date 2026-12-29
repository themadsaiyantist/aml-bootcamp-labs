import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

listings = pd.read_csv("listings.csv")
y = listings["sold_in_30_days"]
X_train, X_test, y_train, y_test = train_test_split(
    listings[["price", "distance_km"]], y,
    test_size=0.2, random_state=42, stratify=y
)
line = make_pipeline(StandardScaler(), LinearRegression())
line.fit(X_train, y_train.astype(int))
out = line.predict(X_test)
print((out < 0).sum(), out.min().round(3))  # 1 -0.044

model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X_train, y_train)
w = model[-1].coef_[0]
b = model[-1].intercept_[0]
print(w.round(3), round(b, 3))              # [-0.29  -0.315] -1.383
five = X_test.head(5)
scaled = model[0].transform(five)  # the training rows' scaler
z = scaled @ w + b
p = 1 / (1 + np.exp(-z))
print(z.round(3))
print(p.round(3))
print(np.allclose(p, model.predict_proba(five)[:, 1]))
print(np.allclose(z, model.decision_function(five)))
odds = p[0] / (1 - p[0])
print(round(odds, 3), round(np.log(odds), 3), round(z[0], 3))
