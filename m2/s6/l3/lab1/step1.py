import pandas as pd

jan = pd.DataFrame({
    "neighborhood": ["Downtown", "Eastgate"],
    "price": [268_000, 476_000],
})
feb = pd.DataFrame({
    "neighborhood": ["Riverside", "Hillcrest"],
    "price": [281_000, 150_000],
})
mar = pd.DataFrame({
    "neighborhood": ["Lakeview", "Northend"],
    "price": [437_000, 173_000],
})
stacked = pd.concat([jan, feb, mar], keys=["jan", "feb", "mar"])
print(stacked)
print(stacked.loc["feb"])

apr = pd.DataFrame({"neighborhood": ["Southgate"], "Price": [203_000]})
year = pd.concat([jan, feb, mar, apr], ignore_index=True)
print(year.columns.tolist())
print(year.isna().sum().to_dict())
listings = pd.read_csv("housing.csv").drop_duplicates()
extreme = (
    (listings["price"] > 2_000_000)
    | (listings["area_sqm"] > 1_000)
    | (listings["rooms"] > 20)
)
listings = listings[~extreme].reset_index(drop=True)

area_means = (
    listings.groupby("neighborhood")["area_sqm"].mean().round(1).reset_index()
)
with_area = listings.merge(
    area_means,
    on="neighborhood",
    how="left",
    suffixes=("", "_nb_mean"),
)
print(with_area[["neighborhood", "area_sqm", "area_sqm_nb_mean"]].head(3))
print(with_area.shape)
