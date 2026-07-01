import pandas as pd

# Load data
df = pd.read_csv("books_dataset.csv")

print("===== 1. BASIC STRUCTURE =====")
print(df.shape)        # (rows, columns)
print(df.dtypes)        # data types of each column
print(df.head())

print("\n===== 2. MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== 3. DUPLICATES =====")
print("Duplicate rows:", df.duplicated().sum())

print("\n===== 4. SUMMARY STATISTICS (numeric columns) =====")
print(df.describe())

print("\n===== 5. RATING DISTRIBUTION =====")
print(df["rating"].value_counts().sort_index())

print("\n===== 6. AVAILABILITY BREAKDOWN =====")
print(df["availability"].value_counts())

print("\n===== 7. PRICE INSIGHTS =====")
print("Most expensive book:")
print(df.loc[df["price_gbp"].idxmax(), ["title", "price_gbp"]])

print("\nCheapest book:")
print(df.loc[df["price_gbp"].idxmin(), ["title", "price_gbp"]])

print("\nAverage price by rating:")
print(df.groupby("rating")["price_gbp"].mean().round(2))

print("\n===== 8. CORRELATION CHECK =====")
print(df[["price_gbp", "rating"]].corr())