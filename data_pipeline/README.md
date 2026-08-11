# Module 1 — Data Pipeline

## Overview

This module implements a complete data-engineering pipeline for book data.

The pipeline performs:

- Web scraping using `requests` and `BeautifulSoup`
- Data cleaning using `pandas`
- GBP to INR price conversion
- Data storage in SQLite
- Database normalization using `books` and `categories` tables
- SQL analysis queries
- Query output generation

---

## Project Structure

```text
data_pipeline/
│
├── scrape_books.py
├── create_database.py
├── sql_queries.py
├── pipeline.ipynb
├── books.csv
├── books.db
├── queries.sql
├── query_outputs.txt
└── README.md
```
---

## Web Scraping

The `scrape_books.py` script collects book information from Books to Scrape.

It scrapes 5 pages and collects 100 books.

The extracted information includes:

- Title
- Price
- Star rating
- Availability
- Category

The data is cleaned using Pandas and additional columns are created:

- `price_gbp`
- `rating`
- `in_stock`
- `price_inr`

The cleaned dataset is saved as:

```text
data_pipeline/books.csv
```

---

## SQLite Database

The `create_database.py` script creates the SQLite database:

```text
data_pipeline/books.db
```

The database uses two normalized tables:

- `books`
- `categories`

The `books` table references the `categories` table using `category_id`.

---

## SQL Analysis

The `sql_queries.py` script performs SQL analysis using:

- SELECT
- WHERE
- ORDER BY
- LIMIT
- DISTINCT
- BETWEEN
- JOIN
- GROUP BY
- COUNT
- AVG

The SQL queries are saved in:

```text
data_pipeline/queries.sql
```

The query results are saved in:

```text
data_pipeline/query_outputs.txt
```

---

## How to Run

From the project root, run the following commands in order:

```bash
python data_pipeline/scrape_books.py
python data_pipeline/create_database.py
python data_pipeline/sql_queries.py
```

---

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas
- SQLite
- SQL

---

## Result

The Module 1 pipeline performs:

```text
Web Scraping
      ↓
Data Cleaning
      ↓
GBP to INR Conversion
      ↓
CSV Dataset
      ↓
SQLite Database
      ↓
SQL Analysis
      ↓
Query Results
```

Module 1 data pipeline completed successfully.