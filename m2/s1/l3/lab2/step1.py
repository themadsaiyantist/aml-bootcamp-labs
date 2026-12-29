import sqlite3

con = sqlite3.connect("housing.db")
strong = con.execute("""
    SELECT neighborhood, ROUND(AVG(price / area_sqm), 1) AS avg_ppsqm
    FROM listings
    WHERE price IS NOT NULL
    GROUP BY neighborhood
    HAVING COUNT(*) >= 2 AND AVG(price / area_sqm) > 3500
    ORDER BY avg_ppsqm DESC
""").fetchall()
print(strong)
above = con.execute("""
    WITH hood AS (
        SELECT neighborhood, AVG(price / area_sqm) AS avg_ppsqm
        FROM listings
        GROUP BY neighborhood
    )
    SELECT l.id, ROUND(l.price / l.area_sqm, 1), ROUND(h.avg_ppsqm, 1)
    FROM listings AS l
    JOIN hood AS h ON l.neighborhood = h.neighborhood
    WHERE l.price / l.area_sqm > h.avg_ppsqm
    ORDER BY l.id
""").fetchall()
print(above)
newest = con.execute("""
    WITH ranked AS (
        SELECT id, neighborhood, listed_on,
               ROW_NUMBER() OVER (
                   PARTITION BY neighborhood
                   ORDER BY listed_on DESC, id DESC
               ) AS rn
        FROM listings
    )
    SELECT neighborhood, id, listed_on FROM ranked
    WHERE rn = 1
    ORDER BY neighborhood
""").fetchall()
for row in newest:
    print(row)
con.close()
