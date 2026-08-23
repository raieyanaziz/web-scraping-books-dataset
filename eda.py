import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ==========================================
# 1. LOAD DATASET
# ==========================================

df = pd.read_csv("books_dataset.csv")

df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^0-9.]", "", regex=True)
    .astype(float)
)

print("\n========== DATASET OVERVIEW ==========")

print("\nFirst 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nDataset information:")
df.info()


# ==========================================
# 2. CHECK FOR MISSING VALUES
# ==========================================

print("\n========== MISSING VALUES ==========")

print(df.isnull().sum())


# ==========================================
# 3. CHECK FOR DUPLICATES
# ==========================================

print("\n========== DUPLICATES ==========")

print("Duplicate rows:", df.duplicated().sum())


# ==========================================
# 4. BASIC STATISTICS
# ==========================================

print("\n========== DESCRIPTIVE STATISTICS ==========")

print(df.describe())


# ==========================================
# 5. PRICE ANALYSIS
# ==========================================

print("\n========== PRICE ANALYSIS ==========")

print("Average price:", round(df["Price"].mean(), 2))
print("Minimum price:", round(df["Price"].min(), 2))
print("Maximum price:", round(df["Price"].max(), 2))
print("Median price:", round(df["Price"].median(), 2))


# Most expensive book

most_expensive = df.loc[df["Price"].idxmax()]

print("\nMost expensive book:")
print("Title:", most_expensive["Title"])
print("Price:", most_expensive["Price"])


# Cheapest book

cheapest = df.loc[df["Price"].idxmin()]

print("\nCheapest book:")
print("Title:", cheapest["Title"])
print("Price:", cheapest["Price"])


# ==========================================
# 6. RATING ANALYSIS
# ==========================================

print("\n========== RATING ANALYSIS ==========")

print("\nRating distribution:")
print(df["Rating"].value_counts().sort_index())

print("\nAverage rating:", round(df["Rating"].mean(), 2))


# ==========================================
# 7. CATEGORY ANALYSIS
# ==========================================

print("\n========== CATEGORY ANALYSIS ==========")

print("\nNumber of books per category:")
print(df["Category"].value_counts())


print("\nAverage price by category:")

category_price = (
    df.groupby("Category")["Price"]
    .mean()
    .sort_values(ascending=False)
)

print(category_price)


# ==========================================
# 8. RATING VS PRICE
# ==========================================

print("\n========== RATING VS PRICE ==========")

rating_price = (
    df.groupby("Rating")["Price"]
    .mean()
)

print(rating_price)


correlation = df["Price"].corr(df["Rating"])

print("\nPrice-Rating correlation:", round(correlation, 3))


# ==========================================
# 9. CREATE PLOTS FOLDER
# ==========================================

os.makedirs("plots", exist_ok=True)


# ==========================================
# 10. PRICE DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 6))

sns.histplot(df["Price"], bins=20, kde=True)

plt.title("Distribution of Book Prices")
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("plots/price_distribution.png")

plt.show()


# ==========================================
# 11. RATING DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Rating"
)

plt.title("Distribution of Book Ratings")
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()

plt.savefig("plots/rating_distribution.png")

plt.show()


# ==========================================
# 12. BOOKS PER CATEGORY
# ==========================================

category_counts = df["Category"].value_counts()

plt.figure(figsize=(12, 8))

category_counts.head(15).sort_values().plot(
    kind="barh"
)

plt.title("Top 15 Categories by Number of Books")
plt.xlabel("Number of Books")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig("plots/books_by_category.png")

plt.show()


# ==========================================
# 13. AVERAGE PRICE BY CATEGORY
# ==========================================

top_categories = category_price.head(15).sort_values()

plt.figure(figsize=(12, 8))

top_categories.plot(
    kind="barh"
)

plt.title("Top 15 Categories by Average Price")
plt.xlabel("Average Price (£)")
plt.ylabel("Category")

plt.tight_layout()

plt.savefig("plots/average_price_by_category.png")

plt.show()


# ==========================================
# 14. PRICE VS RATING
# ==========================================

plt.figure(figsize=(8, 6))

sns.boxplot(
    data=df,
    x="Rating",
    y="Price"
)

plt.title("Book Price by Rating")
plt.xlabel("Rating")
plt.ylabel("Price (£)")

plt.tight_layout()

plt.savefig("plots/price_vs_rating.png")

plt.show()


# ==========================================
# 15. OUTLIER DETECTION
# ==========================================

Q1 = df["Price"].quantile(0.25)
Q3 = df["Price"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["Price"] < lower_bound) |
    (df["Price"] > upper_bound)
]

print("\n========== OUTLIERS ==========")

print("Number of price outliers:", len(outliers))

if len(outliers) > 0:
    print("\nOutlier books:")
    print(
        outliers[
            ["Title", "Price", "Rating", "Category"]
        ]
    )


# ==========================================
# 16. FINAL SUMMARY
# ==========================================

print("\n========== EDA SUMMARY ==========")

print("Total books:", len(df))

print("Total categories:", df["Category"].nunique())

print("Average price:", round(df["Price"].mean(), 2))

print("Average rating:", round(df["Rating"].mean(), 2))

print(
    "Most common category:",
    df["Category"].value_counts().idxmax()
)

print(
    "Most common rating:",
    df["Rating"].value_counts().idxmax()
)

print(
    "Price-Rating correlation:",
    round(correlation, 3)
)

print("\nEDA completed successfully.")
print("Charts saved inside the 'plots' folder.")