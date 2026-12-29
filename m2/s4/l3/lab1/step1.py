import pandas as pd

with open("agent_export.csv", "w", encoding="utf-8") as f:
    f.write("listing_ref;price;area_sqm;rooms\n")
    f.write("00417;299000;76.5;3\n")
    f.write("00418;315000;-;4\n")
    f.write("01022;188000;54.0;2\n")

print(pd.read_csv("agent_export.csv").shape)

raw = pd.read_csv("agent_export.csv", sep=";")
print(raw.dtypes)
print(raw)
# listing_ref lost its leading zeros as int64, and area_sqm is text
# because of the "-".
export = pd.read_csv(
    "agent_export.csv",
    sep=";",
    dtype={"listing_ref": "str"},
    na_values=["-"],
)
print(export.dtypes)
print(export)
housing = pd.read_csv("housing.csv")
from_json = pd.read_json("housing.json")
from_excel = pd.read_excel("housing.xlsx")
sheets = pd.read_excel("housing.xlsx", sheet_name=None)
print(from_json.equals(housing))   # True
print(from_excel.equals(housing))  # True
print(list(sheets))                # ['Sheet1']
