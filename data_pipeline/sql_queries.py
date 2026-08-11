import sqlite3
import pandas as pd


# ==========================================
# DATABASE PATH
# ==========================================

database_path = "data_pipeline/books.db"

conn = sqlite3.connect(database_path)


print("=" * 60)
print("MODULE 1 - SQL QUERIES")
print("=" * 60)


# ==========================================
# QUERY 1 - HIGH RATED BOOKS
# ==========================================

query1 = """
SELECT
    title,
    price_gbp,
    rating
FROM books
WHERE rating >= 4
ORDER BY rating DESC, title
LIMIT 10
"""

result1 = pd.read_sql(query1, conn)

print("\nQUERY 1 - Books with rating >= 4")
print(result1)


# ==========================================
# QUERY 2 - MOST EXPENSIVE BOOKS
# ==========================================

query2 = """
SELECT
    title,
    price_gbp,
    price_inr
FROM books
ORDER BY price_gbp DESC
LIMIT 10
"""

result2 = pd.read_sql(query2, conn)

print("\nQUERY 2 - Most expensive books")
print(result2)


# ==========================================
# QUERY 3 - DISTINCT RATINGS
# ==========================================

query3 = """
SELECT DISTINCT
    rating
FROM books
ORDER BY rating
"""

result3 = pd.read_sql(query3, conn)

print("\nQUERY 3 - Distinct ratings")
print(result3)


# ==========================================
# QUERY 4 - PRICE BETWEEN
# ==========================================

query4 = """
SELECT
    title,
    price_gbp,
    rating
FROM books
WHERE price_gbp BETWEEN 20 AND 40
ORDER BY price_gbp
LIMIT 10
"""

result4 = pd.read_sql(query4, conn)

print("\nQUERY 4 - Books priced between 20 and 40 GBP")
print(result4)


# ==========================================
# QUERY 5 - JOIN BOOKS + CATEGORIES
# ==========================================

query5 = """
SELECT
    b.title,
    c.category_name,
    b.price_gbp,
    b.price_inr,
    b.rating,
    b.in_stock
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
ORDER BY b.rating DESC, b.title
LIMIT 10
"""

result5 = pd.read_sql(query5, conn)

print("\nQUERY 5 - Books with category names")
print(result5)


# ==========================================
# QUERY 6 - CATEGORY COUNTS
# ==========================================

query6 = """
SELECT
    c.category_name,
    COUNT(b.book_id) AS total_books
FROM categories c
LEFT JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name
ORDER BY total_books DESC
"""

result6 = pd.read_sql(query6, conn)

print("\nQUERY 6 - Number of books in each category")
print(result6)


# ==========================================
# QUERY 7 - AVERAGE PRICE
# ==========================================

query7 = """
SELECT
    ROUND(AVG(price_gbp), 2) AS average_price_gbp,
    ROUND(AVG(price_inr), 2) AS average_price_inr
FROM books
"""

result7 = pd.read_sql(query7, conn)

print("\nQUERY 7 - Average book price")
print(result7)


# ==========================================
# SAVE SQL FILE
# ==========================================

queries_sql = """
-- Query 1
SELECT title, price_gbp, rating
FROM books
WHERE rating >= 4
ORDER BY rating DESC, title
LIMIT 10;

-- Query 2
SELECT title, price_gbp, price_inr
FROM books
ORDER BY price_gbp DESC
LIMIT 10;

-- Query 3
SELECT DISTINCT rating
FROM books
ORDER BY rating;

-- Query 4
SELECT title, price_gbp, rating
FROM books
WHERE price_gbp BETWEEN 20 AND 40
ORDER BY price_gbp
LIMIT 10;

-- Query 5
SELECT
    b.title,
    c.category_name,
    b.price_gbp,
    b.price_inr,
    b.rating,
    b.in_stock
FROM books b
JOIN categories c
    ON b.category_id = c.category_id
ORDER BY b.rating DESC, b.title
LIMIT 10;

-- Query 6
SELECT
    c.category_name,
    COUNT(b.book_id) AS total_books
FROM categories c
LEFT JOIN books b
    ON c.category_id = b.category_id
GROUP BY c.category_name
ORDER BY total_books DESC;

-- Query 7
SELECT
    ROUND(AVG(price_gbp), 2) AS average_price_gbp,
    ROUND(AVG(price_inr), 2) AS average_price_inr
FROM books;
"""

with open(
    "data_pipeline/queries.sql",
    "w",
    encoding="utf-8"
) as file:
    file.write(queries_sql)


# ==========================================
# SAVE QUERY OUTPUTS
# ==========================================

results = {
    "QUERY 1 - Rating >= 4": result1,
    "QUERY 2 - Most Expensive": result2,
    "QUERY 3 - Distinct Ratings": result3,
    "QUERY 4 - Price Between 20 and 40": result4,
    "QUERY 5 - Join": result5,
    "QUERY 6 - Category Count": result6,
    "QUERY 7 - Average Price": result7
}

with open(
    "data_pipeline/query_outputs.txt",
    "w",
    encoding="utf-8"
) as file:

    for name, result in results.items():

        file.write("\n")
        file.write("=" * 70)
        file.write("\n")

        file.write(name)

        file.write("\n")
        file.write("=" * 70)
        file.write("\n\n")

        file.write(
            result.to_string(index=False)
        )

        file.write("\n\n")


conn.close()


print("\nSQL file created:")
print("data_pipeline/queries.sql")

print("\nQuery output file created:")
print("data_pipeline/query_outputs.txt")

print("\n" + "=" * 60)
print("SQL QUERIES COMPLETED")
print("=" * 60)