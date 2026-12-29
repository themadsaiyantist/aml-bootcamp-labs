import pandas as pd

listings = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (listings["price"] > 2_000_000)
    | (listings["area_sqm"] > 1_000)
    | (listings["rooms"] > 20)
)
listings = listings[~extreme].reset_index(drop=True)
regions = pd.read_csv("regions.csv")

for how in ["inner", "left", "right", "outer"]:
    joined = listings.merge(regions, on="neighborhood", how=how)
    print(how, len(joined), joined["neighborhood"].nunique())

try:
    listings.merge(
        regions,
        on="neighborhood",
        how="left",
        validate="many_to_one",
    )
except pd.errors.MergeError as err:
    print(str(err).splitlines()[0])
# Decision: Riverside keeps its last row, 3.7 km.
lookup = regions.drop_duplicates(subset="neighborhood", keep="last")
audit = listings.merge(
    lookup,
    on="neighborhood",
    how="outer",
    validate="many_to_one",
    indicator=True,
)
# {'both': 164, 'left_only': 36, 'right_only': 0}
print(audit["_merge"].value_counts().to_dict())
# ['Southgate']
print(audit.loc[audit["_merge"] == "left_only", "neighborhood"].unique().tolist())

raw = listings.merge(regions, on="neighborhood", how="left")
# {'Central': 2.7, 'East': 5.1, 'North': 8.57, 'West': nan}
print(audit.groupby("region")["distance_to_center_km"].mean().round(2).to_dict())
# {'Central': 3.0, 'East': 5.1, 'North': 8.57, 'West': nan}
print(raw.groupby("region")["distance_to_center_km"].mean().round(2).to_dict())
# Central 2.7: 18 Downtown rows at 1.2 and 27 Riverside rows at 3.7.
# Central 3.0: the 27 Riverside rows counted twice, at 3.5 and at 3.7.
