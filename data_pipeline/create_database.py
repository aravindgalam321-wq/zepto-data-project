import sqlite3
import pandas as pd


# ==========================================
# FILE PATHS
# ==========================================

csv_path = "data_pipeline/books.csv"
database_path = "data_pipeline/books.db"


# ==========================================
# LOAD CLEANED CSV
# ==========================================

df = pd.read_csv(csv_path)

print("=" * 60)
print("MODULE 1 - CREATE DATABASE")
print("=" * 60)

print("\nBooks loaded from CSV:")
print(len(df))

print("\nColumns:")
print(df.columns.tolist())


# ==========================================
# CONNECT TO SQLITE
# ==========================================

conn = sqlite3.connect(database_path)

conn.execute("PRAGMA foreign_keys = ON")


# ==========================================
# DROP OLD TABLES
# ==========================================

conn.execute("DROP TABLE IF EXISTS books")
conn.execute("DROP TABLE IF EXISTS categories")


# ==========================================
# CREATE CATEGORIES TABLE
# ==========================================

conn.execute("""
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT UNIQUE NOT NULL
)
""")


# ==========================================
# CREATE BOOKS TABLE
# ==========================================

conn.execute("""
CREATE TABLE books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    price_gbp REAL NOT NULL,
    price_inr REAL NOT NULL,
    rating INTEGER NOT NULL,
    in_stock INTEGER NOT NULL,
    category_id INTEGER NOT NULL,

    FOREIGN KEY (category_id)
        REFERENCES categories(category_id)
)
""")


# ==========================================
# INSERT CATEGORIES
# ==========================================

categories = sorted(
    df["category"]
    .dropna()
    .unique()
)

for category in categories:

    conn.execute(
        """
        INSERT INTO categories (category_name)
        VALUES (?)
        """,
        (category,)
    )

conn.commit()


print("\nCategories inserted:")
print(len(categories))


# ==========================================
# CREATE CATEGORY LOOKUP
# ==========================================

category_rows = conn.execute(
    """
    SELECT category_id, category_name
    FROM categories
    """
).fetchall()

category_lookup = {
    category_name: category_id
    for category_id, category_name
    in category_rows
}


# ==========================================
# INSERT BOOKS
# ==========================================

for _, row in df.iterrows():

    category_id = category_lookup[
        row["category"]
    ]

    conn.execute(
        """
        INSERT INTO books
        (
            title,
            price_gbp,
            price_inr,
            rating,
            in_stock,
            category_id
        )
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            row["title"],
            float(row["price_gbp"]),
            float(row["price_inr"]),
            int(row["rating"]),
            int(row["in_stock"]),
            category_id
        )
    )

conn.commit()


# ==========================================
# VERIFY COUNTS
# ==========================================

book_count = conn.execute(
    "SELECT COUNT(*) FROM books"
).fetchone()[0]

category_count = conn.execute(
    "SELECT COUNT(*) FROM categories"
).fetchone()[0]


print("\nBooks inserted:")
print(book_count)

print("\nCategories in database:")
print(category_count)


# ==========================================
# SHOW SAMPLE JOIN RESULT
# ==========================================

sample_rows = conn.execute(
    """
    SELECT
        b.book_id,
        b.title,
        b.price_gbp,
        b.price_inr,
        b.rating,
        b.in_stock,
        c.category_name
    FROM books b
    JOIN categories c
        ON b.category_id = c.category_id
    LIMIT 5
    """
).fetchall()


print("\nFirst 5 books from database:")

for row in sample_rows:
    print(row)


# ==========================================
# CLOSE CONNECTION
# ==========================================

conn.close()


print("\nDatabase created successfully:")
print(database_path)

print("\n" + "=" * 60)
print("CREATE DATABASE COMPLETED")
print("=" * 60)