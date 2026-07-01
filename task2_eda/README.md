\# Task 2 - Exploratory Data Analysis (EDA)



\## Objective

Explore the scraped books dataset to understand its structure, identify

patterns, and extract meaningful insights before visualization.



\## Tools Used

\- Python

\- pandas



\## Questions Explored

1\. What is the price range of books?

2\. Are higher-rated books more expensive?

3\. How are star ratings distributed across books?

4\. Are all books available in stock?



\## Key Findings

\- 100 books scraped, no missing values, no duplicates.

\- Price ranges from £10.16 to £58.11, average £34.56.

\- Ratings are evenly spread across 1–5 stars.

\- Weak negative correlation (-0.12) between price and rating — pricing is

&#x20; independent of rating.

\- 5-star books average cheaper (£30.01) than 1-star books (£35.52).

\- All 100 books are listed as "In stock."



\## Files

\- `eda.py` — main analysis script

\- `books\_dataset.csv` — dataset used for analysis

\- `findings.md` — detailed written findings



\## How to Run

```bash

pip install pandas

python eda.py

```

