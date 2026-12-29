import sqlite3

SCHOOLS = [
    ("Downtown", "Central High", 8.1),
    ("Downtown", "Harbor Academy", 7.4),
    ("Riverside", "River Prep", 6.9),
    ("Hillcrest", "Hill School", 9.0),
    ("Hillcrest", "Crest Academy", 8.6),
    ("Eastgate", "East Primary", 5.8),
    ("Lakeview", "Lake School", 7.7),
]

con = sqlite3.connect("housing.db")
con.execute("DROP TABLE IF EXISTS schools")
con.execute("""
    CREATE TABLE schools (
        neighborhood TEXT,
        school TEXT,
        rating REAL
    ) STRICT
""")
con.executemany("INSERT INTO schools VALUES (?, ?, ?)", SCHOOLS)
con.commit()

before = con.execute("SELECT COUNT(*) FROM listings").fetchone()[0]
after = con.execute("""
    SELECT COUNT(*) FROM listings AS l
    LEFT JOIN schools AS s ON l.neighborhood = s.neighborhood
""").fetchone()[0]
print(before, after)
print(con.execute("""
    SELECT neighborhood, COUNT(*) FROM schools
    GROUP BY neighborhood HAVING COUNT(*) > 1
""").fetchall())
print(con.execute("""
    SELECT l.id, l.neighborhood FROM listings AS l
    LEFT JOIN schools AS s ON l.neighborhood = s.neighborhood
    WHERE s.neighborhood IS NULL
""").fetchall())
in_where = con.execute("""
    SELECT l.id, s.school FROM listings AS l
    LEFT JOIN schools AS s ON l.neighborhood = s.neighborhood
    WHERE s.rating >= 8
    ORDER BY l.id, s.school
""").fetchall()
in_on = con.execute("""
    SELECT l.id, s.school FROM listings AS l
    LEFT JOIN schools AS s ON l.neighborhood = s.neighborhood AND s.rating >= 8
    ORDER BY l.id, s.school
""").fetchall()
print(len(in_where), len(in_on))
for row in in_on:
    print(row)
con.close()
