import sqlite3

# Requirement 1: Create Schema
db = sqlite3.connect("Bookstore.db")
cr = db.cursor()
# 2. Read and execute the original .sql file
with open("bookstore_setup.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

cr.executescript(sql_script)
# Requirement 2: Insert Data
Data = {
    "Authors": [
        (1, "Naguib Mahfouz", 1911),
        (2, "Taha Hussein", 1889),
        (3, "Nawal El Saadawi", 1931),
        (4, "Tawfiq al-Hakim", 1898),
        (5, "Ahmed Khaled Tawfik ", 1962),
    ],
    "Books": [
        (1, "Palace Walk", 1, 100),
        (2, "Midaq Alley", 1, 120),
        (3, "Children of Gebelawi", 1, 120),
        (4, "The Days", 2, 130),
        (5, "The Call of the Curlew", 2, 140),
        (6, "Woman at Point Zero", 3, 120),
        (7, "God Dies by the Nile", 3, 170),
        (8, "Return of the Spirit ", 4, 200),
        (9, "Diary of a Country Prosecutor ", 4, 160),
        (10, "Utopia", 5, 180),
    ],
    "Sales": [
        (1, 1, "2026-01-18", 150),
        (2, 1, "2026-11-12", 10),
        (3, 2, "2026-06-11", 12),
        (4, 3, "2026-04-10", 20),
        (5, 4, "2026-02-28", 50),
        (6, 6, "2026-01-12", 40),
        (7, 7, "2026-08-19", 90),
        (8, 10, "2026-05-08", 60),
        (9, 9, "2026-01-12", 30),
        (10, 6, "2026-02-15", 10),
        (11, 5, "2026-02-15", 60),
        (12, 4, "2026-02-11", 10),
        (13, 3, "2026-04-14", 50),
        (14, 2, "2026-05-19", 20),
        (15, 3, "2026-04-28", 110),
        (16, 5, "2026-09-27", 500),
        (17, 8, "2026-09-30", 10),
    ],
}
for table in Data.keys():
    for element in Data[table]:
        cr.execute(f"INSERT INTO {table} VALUES {element}")
db.commit()
cr.execute("SELECT COUNT(*) FROM Books WHERE author_id IS NULL")
result = cr.fetchone()
print(f"Number of books with no author: {result[0]}")

# Requirement 3: Queries & Joins
# Query 1
cr.execute(
    "SELECT B.title, A.name FROM Books B JOIN Authors A ON B.author_id = A.author_id"
)
result = cr.fetchall()
print(f"Query 1: \n{set(result)}\n")
# Query 2
cr.execute("SELECT book_id, SUM(quantity) AS total_sold FROM Sales GROUP BY book_id")
result = cr.fetchall()
print(f"Query 2: \n{set(result)}\n")
# Query 3
cr.execute(
    "SELECT B.title, S.sale_date, S.quantity FROM Books B INNER JOIN Sales S ON B.book_id = S.book_id"
)
result = cr.fetchall()
print(f"Query 3: \n{set(result)}\n")

db.close()
