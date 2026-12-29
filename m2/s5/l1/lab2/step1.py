import pandas as pd

df = pd.read_csv("housing.csv")
drops = {
    "any gap": df.dropna(),
    "price": df.dropna(subset=["price"]),
    "price or date": df.dropna(subset=["price", "listing_date"]),
}
for name, kept in drops.items():
    print(name, len(kept), len(df) - len(kept))
