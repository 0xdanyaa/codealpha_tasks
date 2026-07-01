\# Task 3 - Data Visualization



\## Objective

Transform the scraped books dataset into meaningful visual charts using

Matplotlib and Seaborn.



\## Tools Used

\- Python

\- Matplotlib

\- Seaborn

\- Pandas



\## Charts Created



| Chart | Description |

|-------|-------------|

| chart1\_rating\_distribution.png | Bar chart showing how many books fall under each star rating |

| chart2\_price\_distribution.png | Histogram showing the spread of book prices |

| chart3\_avg\_price\_by\_rating.png | Average price grouped by star rating |

| chart4\_price\_vs\_rating.png | Scatter plot exploring price vs rating relationship |

| chart5\_top10\_expensive.png | Top 10 most expensive books in the dataset |



\## Key Insights

\- Ratings are fairly evenly distributed across 1 to 5 stars.

\- Book prices range from £10.16 to £58.11, with most clustered around £34.

\- Higher-rated books are not necessarily more expensive (weak negative

&#x20; correlation of -0.12).

\- 5-star books actually average cheaper (£30.01) than 1-star books (£35.52).



\## How to Run

```bash

pip install pandas matplotlib seaborn

python visualize.py

```

