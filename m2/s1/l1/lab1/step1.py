import sqlite3

VALUATIONS = [
    (1, 1, "baseline", 455500, "2024-03-05"),
    (2, 1, "gbm", 468250, "2024-03-05"),
    (3, 7, "baseline", 431000, "2024-03-20"),
    (4, 7, "gbm", 418900, "2024-03-20"),
]
INSERT = "INSERT INTO valuations VALUES (?, ?, ?, ?, ?)"

con = sqlite3.connect("housing.db")
con.execute("DROP TABLE IF EXISTS valuations")
con.execute("""
    CREATE TABLE valuations (
        id INTEGER PRIMARY KEY,
        listing_id INTEGER NOT NULL,
        model TEXT NOT NULL,
        estimate INTEGER NOT NULL,
        valued_on TEXT NOT NULL
    ) STRICT
""")
con.executemany(INSERT, VALUATIONS)
con.commit()

try:
    con.execute(INSERT, (5, 10, "baseline", "415k", "2024-03-26"))
except sqlite3.IntegrityError as err:
    print(err)

with con:                              # commits on a clean exit
    con.execute(INSERT, (None, 10, "gbm", 391200, "2024-03-26"))
other = sqlite3.connect("housing.db")  # a second, separate connection
print(other.execute("SELECT id FROM valuations").fetchall())
other.close()

cur = con.execute("""
    SELECT id, model, estimate / 1000, ROUND(estimate / 1000.0, 1) AS estimate_k
    FROM valuations
""")
for row in cur.fetchall():
    print(row)
print(con.execute("SELECT DISTINCT model FROM valuations").fetchall())
con.close()
