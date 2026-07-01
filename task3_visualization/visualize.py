import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("books_dataset.csv")

sns.set_theme(style="darkgrid")

# ── Chart 1: Rating Distribution (Bar Chart) ──────────────────────────────
plt.figure(figsize=(7, 4))
rating_counts = df["rating"].value_counts().sort_index()
sns.barplot(x=rating_counts.index, y=rating_counts.values, palette="Blues_d")
plt.title("Rating Distribution of Books")
plt.xlabel("Star Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("chart1_rating_distribution.png")
plt.close()
print("Saved chart1_rating_distribution.png")

# ── Chart 2: Price Distribution (Histogram) ───────────────────────────────
plt.figure(figsize=(7, 4))
sns.histplot(df["price_gbp"], bins=10, color="steelblue", kde=True)
plt.title("Price Distribution of Books")
plt.xlabel("Price (£)")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("chart2_price_distribution.png")
plt.close()
print("Saved chart2_price_distribution.png")

# ── Chart 3: Average Price by Rating (Bar Chart) ──────────────────────────
plt.figure(figsize=(7, 4))
avg_price = df.groupby("rating")["price_gbp"].mean().round(2)
sns.barplot(x=avg_price.index, y=avg_price.values, palette="Oranges_d")
plt.title("Average Price by Star Rating")
plt.xlabel("Star Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.savefig("chart3_avg_price_by_rating.png")
plt.close()
print("Saved chart3_avg_price_by_rating.png")

# ── Chart 4: Price vs Rating (Scatter Plot) ───────────────────────────────
plt.figure(figsize=(7, 4))
sns.scatterplot(data=df, x="rating", y="price_gbp", alpha=0.6, color="tomato")
plt.title("Price vs Rating")
plt.xlabel("Star Rating")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("chart4_price_vs_rating.png")
plt.close()
print("Saved chart4_price_vs_rating.png")

# ── Chart 5: Top 10 Most Expensive Books (Horizontal Bar) ─────────────────
plt.figure(figsize=(9, 5))
top10 = df.nlargest(10, "price_gbp")
sns.barplot(data=top10, x="price_gbp", y="title", palette="Reds_d")
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Price (£)")
plt.ylabel("")
plt.tight_layout()
plt.savefig("chart5_top10_expensive.png")
plt.close()
print("Saved chart5_top10_expensive.png")

print("\nAll charts saved successfully!")