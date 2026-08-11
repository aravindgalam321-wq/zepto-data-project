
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
