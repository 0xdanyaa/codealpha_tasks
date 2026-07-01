import re
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = "http://books.toscrape.com/catalogue/page-{}.html"

all_books = []

# Scrape first 5 pages (20 books per page = 100 books, plenty of data)
for page in range(1, 6):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]

        price_text = book.find("p", class_="price_color").text
        price = re.sub(r"[^\d.]", "", price_text) 

        availability = book.find("p", class_="instock availability").text.strip()

        rating_class = book.find("p", class_="star-rating")["class"]
        rating_word = rating_class[1]  # e.g. "Three"
        rating_map = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
        rating = rating_map.get(rating_word, None)

        all_books.append({
            "title": title,
            "price_gbp": float(price),
            "availability": availability,
            "rating": rating
        })

    print(f"Scraped page {page}, total books so far: {len(all_books)}")
    time.sleep(1)  # be polite to the server

# Save to CSV
df = pd.DataFrame(all_books)
df.to_csv("books_dataset.csv", index=False)
print("\nDone! Saved books_dataset.csv")
print(df.head())