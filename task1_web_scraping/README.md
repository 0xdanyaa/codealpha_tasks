\# Task 1 - Web Scraping



\## Objective

Scrape book data (title, price, availability, rating) from books.toscrape.com

using Python.



\## Tools Used

\- Python

\- requests

\- BeautifulSoup

\- pandas



\## How it works

1\. Loops through 5 pages of the book catalogue.

2\. Extracts title, price, availability, and star rating for each book.

3\. Saves all data into a structured CSV file: `books\_dataset.csv`.



\## Output

`books\_dataset.csv` — contains 100 book records used for further EDA and

visualization tasks.



\## Data Quality Note

The £ symbol was corrupted due to encoding issues when reading raw HTML.

Fixed by extracting only numeric characters using regex instead of string

replacement.



\## How to Run

```bash

pip install requests beautifulsoup4 pandas

python scraper.py

```

