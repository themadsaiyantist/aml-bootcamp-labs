import pandas as pd

partner = pd.DataFrame({
    "neighborhood": ["Lakeview", " lakeview", "EASTGATE", "Eastgate ", "Hillcrest", None],
    "condition": ["good", "Excellent", "fair", " good", "poor", "GOOD"],
})

# (a) five spellings and a gap, then three names and a gap
print(partner["neighborhood"].value_counts(dropna=False))
partner["neighborhood"] = partner["neighborhood"].str.strip().str.title()
print(partner["neighborhood"].value_counts(dropna=False))
# (b) contains() is False for the missing name, so exclude it on purpose
nb = partner["neighborhood"]
has_gate = nb.str.contains("gate")
print(has_gate.sum())                  # 2
print((nb.notna() & ~has_gate).sum())  # 3
print(nb.isna().sum())                 # 1

# (c) normalize first, then cast, then prove nothing was lost
grade = pd.CategoricalDtype(["poor", "fair", "good", "excellent"], ordered=True)
cond = partner["condition"].str.strip().str.lower()
print(cond.isna().sum())               # 0
graded = cond.astype(grade)
print(graded.isna().sum())             # 0
print((graded > "fair").sum())         # 4

# (d) four labels over 209 rows
housing = pd.read_csv("housing.csv")
text_bytes = housing["condition"].memory_usage(deep=True)
print(text_bytes)                      # 11358
as_cat = housing["condition"].astype("category")
print(as_cat.memory_usage(deep=True))  # 558
