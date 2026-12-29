import pandas as pd

df = pd.read_csv("housing.csv")

# (a) extra copies against rows involved
print(len(df))                              # 209
print(df.duplicated().sum())                # 5
print(df.duplicated(keep=False).sum())      # 10
deduped = df.drop_duplicates()
print(len(deduped))                         # 204

# (b) the key leaves fewer rows than there are distinct records
key = ["price", "listing_date"]
print(df.duplicated(subset=key).sum())      # 7
print(len(df.drop_duplicates(subset=key)))  # 202
on_key = df.duplicated(subset=key, keep=False)
distinct = on_key & ~df.duplicated(keep=False)
print(df.loc[distinct, ["price", "neighborhood", "listing_date"]])
# Two pairs of different listings share a price and a day, one pair
# because both prices are missing, so the key removes 2 real listings.
# (c) each rule as the condition that breaks it
listed_year = pd.to_datetime(deduped["listing_date"]).dt.year
rooms = deduped["rooms"]
built = deduped["year_built"]
rooms_bad = (rooms < 1) | (rooms > 10)
built_bad = (built < 1950) | (built > listed_year)
print(f"rooms 1-10: {rooms_bad.sum()} broken, {rooms.isna().sum()} unknown")
print(f"built 1950 to listed: {built_bad.sum()} broken, {listed_year.isna().sum()} unknown")
print(deduped.loc[rooms_bad | built_bad, ["rooms", "year_built", "neighborhood"]])
