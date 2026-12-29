import sqlite3

con = sqlite3.connect("housing.db")
summary = con.execute("""
    SELECT COUNT(*), COUNT(condition), COUNT(DISTINCT condition),
           MIN(listed_on), MAX(listed_on)
    FROM listings
""").fetchone()
print(summary)
report = con.execute("""
    SELECT condition, COUNT(*) AS n, ROUND(AVG(area_sqm), 1) AS avg_area,
           ROUND(AVG(price)) AS avg_price
    FROM listings
    GROUP BY condition
    ORDER BY avg_price DESC
""").fetchall()
for row in report:
    print(row)
priced = con.execute("SELECT COUNT(price) FROM listings").fetchone()[0]
print(priced, sum([row[1] for row in report]))
con.close()
# COUNT(*) per group counts rows whatever their price, so the groups hold all
# 12 listings, while AVG(price) in each group skipped listing 5, the one NULL.
