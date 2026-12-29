import sqlite3

AMENITIES = [
    ("Downtown", 2, 68.5),
    ("Riverside", 4, 52.0),
    ("Hillcrest", 3, 47.5),
    ("Eastgate", 1, 61.0),
    ("Northend", 5, 44.0),
]

con = sqlite3.connect("housing.db")
con.execute("DROP TABLE IF EXISTS amenities")
con.execute("""
    CREATE TABLE amenities (
        neighborhood TEXT PRIMARY KEY,
        parks INTEGER NOT NULL,
        noise_db REAL NOT NULL
    ) STRICT
""")
con.executemany("INSERT INTO amenities VALUES (?, ?, ?)", AMENITIES)
con.commit()
try:
    con.execute("INSERT INTO amenities VALUES (?, ?, ?)", ("Downtown", 3, 66.0))
except sqlite3.IntegrityError as err:
    print(err)

rows = con.execute("""
    SELECT l.id, l.neighborhood, l.price, a.parks, a.noise_db
    FROM listings AS l
    JOIN amenities AS a ON l.neighborhood = a.neighborhood
    ORDER BY l.id
""").fetchall()
for row in rows:
    print(row)
before = con.execute("SELECT COUNT(*) FROM listings").fetchone()[0]
print(before, len(rows))
every = con.execute("SELECT neighborhood FROM listings").fetchall()
all_hoods = {row[0] for row in every}
joined_hoods = {row[1] for row in rows}
print(sorted(all_hoods - joined_hoods))
con.close()
