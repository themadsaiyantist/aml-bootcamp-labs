import sqlite3
import pandas as pd

housing = pd.read_csv("housing.csv")
downtown = housing[housing["neighborhood"] == "Downtown"]
downtown.to_csv("downtown.csv")
print(list(pd.read_csv("downtown.csv").columns)[:3])
downtown.to_csv("downtown.csv", index=False)
print(list(pd.read_csv("downtown.csv").columns)[:3])
con = sqlite3.connect("listings.db")
query = """
    SELECT neighborhood, COUNT(*) AS listings, ROUND(AVG(price)) AS avg_price
    FROM listings
    WHERE rooms >= ?
    GROUP BY neighborhood
    ORDER BY listings DESC, neighborhood
"""
roomy = pd.read_sql(query, con, params=(4,))
print(roomy)
print(roomy.dtypes)
row = pd.DataFrame({
    "price": [295000], "area_sqm": [71.0], "rooms": [2.5],
    "year_built": [1999], "neighborhood": ["Hillcrest"],
    "condition": ["good"], "listing_date": ["2024-12-09"],
})
try:
    row.to_sql("listings", con, if_exists="append", index=False)
except pd.errors.DatabaseError as err:
    print(err.__cause__)
print(con.execute("SELECT COUNT(*) FROM listings").fetchone())
con.close()
