import sqlite3

con = sqlite3.connect("housing.db")
# 'price < ?' is never true for a NULL price
capped = con.execute("""
    SELECT id, neighborhood, price FROM listings
    WHERE neighborhood IN (?, ?) AND price < ?
""", ("Riverside", "Eastgate", 400000))
print(capped.fetchall())

good = con.execute("SELECT id FROM listings WHERE condition = ?", ("good",))
other = con.execute("SELECT id FROM listings WHERE condition != ?", ("good",))
print(len(good.fetchall()), len(other.fetchall()), 12)
print(con.execute("SELECT id FROM listings WHERE condition IS NULL").fetchall())

PAGE = """
    SELECT id, price FROM listings WHERE price IS NOT NULL
    ORDER BY price, id LIMIT ? OFFSET ?
"""
print(con.execute(PAGE, (3, 0)).fetchall())
print(con.execute(PAGE, (3, 3)).fetchall())

ranked = con.execute("""
    SELECT id, ROUND(price / area_sqm, 1) AS price_per_sqm FROM listings
    ORDER BY price_per_sqm NULLS LAST
""")
for row in ranked.fetchall():
    print(row)
con.close()
