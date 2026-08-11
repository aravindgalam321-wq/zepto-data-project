"""
Project : Zepto Data & AI Platform
Module  : Module 1 - Data Pipeline

File    : scrape_books.py

Author  : Galam Aravind

Description:
This script scrapes book data from the public website
https://books.toscrape.com

It performs the following tasks:

1. Scrapes book information from the first 5 catalogue pages.
2. Extracts the real category of every book.
3. Cleans the extracted data.
4. Converts GBP prices into INR using:
   1 GBP = 105.50 INR
5. Saves the cleaned dataset as data_pipeline/books.csv.
"""

import time
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


# ============================================================
# CONFIGURATION
# ============================================================

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

TOTAL_PAGES = 5

GBP_TO_INR = 105.50

OUTPUT_FILE = "data_pipeline/books.csv"


# ============================================================
# REQUEST SESSION WITH RETRIES
# ============================================================

session = requests.Session()

retry_strategy = Retry(
    total=3,
    connect=3,
    read=3,
    backoff_factor=1,
    status_forcelist=[429, 500, 502, 503, 504],
    allowed_methods=["GET"]
)

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)
session.mount("http://", adapter)


# ============================================================
# FETCH WEB PAGE
# ============================================================

def fetch_page(url):
    """
    Download a webpage and return a BeautifulSoup object.

    Parameters:
        url (str): URL of the webpage.

    Returns:
        BeautifulSoup: Parsed HTML if successful.
        None: If the request fails.
    """

    try:
        response = session.get(
            url,
            timeout=(10, 30)
        )

        response.raise_for_status()

        return BeautifulSoup(
            response.text,
            "html.parser"
        )

    except requests.exceptions.RequestException as error:

        print(f"\nFailed to fetch page:")
        print(url)

        print("Error:")
        print(error)

        return None


# ============================================================
# PARSE ONE BOOK
# ============================================================

def parse_book(book, page_url):
    """
    Extract information from one book card.

    This function also opens the individual book page
    to extract the real category.

    Parameters:
        book:
            BeautifulSoup article tag containing one book.

        page_url:
            Current catalogue page URL.

    Returns:
        dict:
            Dictionary containing book information.
    """

    # Book title
    title = book.h3.a["title"]

    # Book price
    price = (
        book.find(
            "p",
            class_="price_color"
        )
        .get_text(strip=True)
    )

    # Star rating
    rating_classes = book.find(
        "p",
        class_="star-rating"
    )["class"]

    star_rating = rating_classes[1]

    # Availability
    availability = (
        book.find(
            "p",
            class_="instock availability"
        )
        .get_text(
            " ",
            strip=True
        )
    )

    # ========================================================
    # GET REAL BOOK CATEGORY
    # ========================================================

    book_link = book.h3.a["href"]

    book_url = urljoin(
        page_url,
        book_link
    )

    book_soup = fetch_page(
        book_url
    )

    category = "Unknown"

    if book_soup is not None:

        breadcrumb = book_soup.select(
            "ul.breadcrumb li a"
        )

        # Expected breadcrumb:
        # Home > Books > Category > Book Title
        if len(breadcrumb) >= 3:

            category = breadcrumb[2].get_text(
                strip=True
            )

    return {
        "title": title,
        "price": price,
        "star_rating": star_rating,
        "availability": availability,
        "category": category
    }


# ============================================================
# SCRAPE BOOKS
# ============================================================

def scrape_books():
    """
    Scrape all books from the first five catalogue pages.

    Returns:
        list:
            List of dictionaries containing book information.
    """

    all_books = []

    for page in range(
        1,
        TOTAL_PAGES + 1
    ):

        print(
            f"\nLoading Page {page}..."
        )

        url = BASE_URL.format(
            page
        )

        soup = fetch_page(
            url
        )

        if soup is None:

            print(
                f"Skipping page {page}"
            )

            continue

        books = soup.find_all(
            "article",
            class_="product_pod"
        )

        print(
            f"Found {len(books)} books"
        )

        for book_number, book in enumerate(
            books,
            start=1
        ):

            print(
                f"  Processing book "
                f"{book_number}/{len(books)}"
            )

            book_data = parse_book(
                book,
                url
            )

            all_books.append(
                book_data
            )

            # Small delay to avoid making
            # requests too quickly
            time.sleep(0.1)

    print(
        f"\nTotal Books Scraped : "
        f"{len(all_books)}"
    )

    return all_books


# ============================================================
# CLEAN DATA
# ============================================================

def clean_data(df):
    """
    Clean the scraped book data.

    Tasks:
    - Convert price to float
    - Convert star rating to integer
    - Convert availability to boolean
    - Handle parsing errors
    """

    # ========================================================
    # CLEAN GBP PRICE
    # ========================================================

    df["price_gbp"] = (
        df["price"]
        .str.replace(
            "Â",
            "",
            regex=False
        )
        .str.replace(
            "£",
            "",
            regex=False
        )
        .str.strip()
    )

    df["price_gbp"] = pd.to_numeric(
        df["price_gbp"],
        errors="coerce"
    )

    # ========================================================
    # CONVERT STAR RATING
    # ========================================================

    rating_map = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    df["rating"] = (
        df["star_rating"]
        .map(rating_map)
    )

    # ========================================================
    # CONVERT AVAILABILITY
    # ========================================================

    df["in_stock"] = (
        df["availability"]
        .str.contains(
            "In stock",
            case=False,
            na=False
        )
    )

    # ========================================================
    # HANDLE MISSING PRICE
    # ========================================================

    if df["price_gbp"].isnull().any():

        median_price = (
            df["price_gbp"]
            .median()
        )

        df["price_gbp"] = (
            df["price_gbp"]
            .fillna(median_price)
        )

    # ========================================================
    # HANDLE MISSING RATING
    # ========================================================

    if df["rating"].isnull().any():

        median_rating = (
            df["rating"]
            .median()
        )

        df["rating"] = (
            df["rating"]
            .fillna(median_rating)
        )

    df["rating"] = (
        df["rating"]
        .round()
        .astype(int)
    )

    # ========================================================
    # HANDLE CATEGORY
    # ========================================================

    df["category"] = (
        df["category"]
        .fillna("Unknown")
        .astype(str)
        .str.strip()
    )

    return df


# ============================================================
# GBP TO INR
# ============================================================

def convert_currency(df):
    """
    Convert book prices from GBP to INR.
    """

    df["price_inr"] = (
        df["price_gbp"]
        * GBP_TO_INR
    ).round(2)

    return df


# ============================================================
# SAVE CSV
# ============================================================

def save_csv(df):
    """
    Save cleaned dataset to CSV.
    """

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8"
    )

    print(
        f"\nDataset saved as "
        f"{OUTPUT_FILE}"
    )


# ============================================================
# MAIN
# ============================================================

def main():

    print(
        "=" * 60
    )

    print(
        "MODULE 1 : DATA PIPELINE"
    )

    print(
        "=" * 60
    )

    # Scrape
    books = scrape_books()

    if len(books) == 0:

        print(
            "\nNo books were scraped."
        )

        return

    # Create dataframe
    df = pd.DataFrame(
        books
    )

    # Clean
    print(
        "\nCleaning data..."
    )

    df = clean_data(
        df
    )

    # Currency conversion
    print(
        "Converting GBP to INR..."
    )

    df = convert_currency(
        df
    )

    # Save
    print(
        "Saving dataset..."
    )

    save_csv(
        df
    )

    # ========================================================
    # RESULTS
    # ========================================================

    print(
        "\nDataset Preview:\n"
    )

    print(
        df.head()
    )

    print(
        "\nDataset Information\n"
    )

    df.info()

    print(
        "\nShape :",
        df.shape
    )

    print(
        "\nNumber of Categories :",
        df["category"].nunique()
    )

    print(
        "\nCategory Counts:\n"
    )

    print(
        df["category"]
        .value_counts()
    )

    print(
        "\nPipeline completed successfully."
    )


# ============================================================
# RUN PROGRAM
# ============================================================

if __name__ == "__main__":
    main()