import numpy as np
import pandas as pd

listings = pd.DataFrame({
    "price": [310000, None, 275000, 248000, None],
    "rooms": [3, 4, 2, None, 5],
    "condition": ["good", "fair", None, "good", "poor"],
})
print(listings)
print(listings.dtypes)
print((listings["price"] == np.nan).sum())
print(listings["price"].isna().sum())
# '== np.nan' is False on every row, gaps included, because NaN
# equals nothing, so it counts 0 where isna counts the 2 real gaps.
