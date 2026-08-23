import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ==========================================
# LOAD DATA
# ==========================================

df = pd.read_csv("books_dataset.csv")

# Clean price
df["Price"] = (
    df["Price"]
    .astype(str)
    .str.replace(r"[^0-9.]", "", regex=True)
    .astype(float)
)

# Convert ratings to numbers if necessary
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

if df["Rating"].dtype == "object":
    df["Rating"] = df["Rating"].map(rating_map)


# Create output folder
os.makedirs("plots", exist_ok=True)


# ==========================================
# VISUALIZATION 1
# PRICE DISTRIBUTION
# ==========================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Price",
    bins=20,
    kde=True
)

plt.title("Distribution of Book Prices", fontsize=16)
plt.xlabel("Price (£)")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("plots/01_price_distribution.png", dpi=300)
plt.show()


# ==========================================
# VISUALIZATION 2
# RATING DISTRIBUTION
# ==========================================

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Rating"
)

plt.title("Distribution of Book Ratings", fontsize=16)
plt.xlabel("Rating")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.savefig("plots/02_rating_distribution.png", dpi=300)
plt.show()


# ==========================================
# VISUALIZATION 3
# TOP 10 CATEGORIES
# ==========================================

category_counts = (
    df["Category"]
    .value_counts()
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))

category_counts.plot(kind="barh")

plt.title("Top 10 Book Categories", fontsize=16)
plt.xlabel("Number of Books")
plt.ylabel("Category")

plt.tight_layout()
plt.savefig("plots/03_top_categories.png", dpi=300)
plt.show()


# ==========================================
# VISUALIZATION 4
# AVERAGE PRICE BY CATEGORY
# ==========================================

average_price = (
    df.groupby("Category")["Price"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
    .sort_values()
)

plt.figure(figsize=(10, 6))

average_price.plot(kind="barh")

plt.title("Top 10 Categories by Average Price", fontsize=16)
plt.xlabel("Average Price (£)")
plt.ylabel("Category")

plt.tight_layout()
plt.savefig("plots/04_average_price_category.png", dpi=300)
plt.show()


# ==========================================
# VISUALIZATION 5
# PRICE VS RATING
# ==========================================

plt.figure(figsize=(9, 6))

sns.boxplot(
    data=df,
    x="Rating",
    y="Price"
)

plt.title("Book Price by Rating", fontsize=16)
plt.xlabel("Rating")
plt.ylabel("Price (£)")

plt.tight_layout()
plt.savefig("plots/05_price_vs_rating.png", dpi=300)
plt.show()


# ==========================================
# VISUALIZATION 6
# TOP 10 MOST EXPENSIVE BOOKS
# ==========================================

expensive_books = (
    df.nlargest(10, "Price")
    .sort_values("Price")
)

plt.figure(figsize=(12, 7))

plt.barh(
    expensive_books["Title"],
    expensive_books["Price"]
)

plt.title("Top 10 Most Expensive Books", fontsize=16)
plt.xlabel("Price (£)")
plt.ylabel("Book")

plt.tight_layout()
plt.savefig("plots/06_most_expensive_books.png", dpi=300)
plt.show()


print("\n===================================")
print("TASK 3 VISUALIZATION COMPLETE")
print("===================================")

print("\nGenerated visualizations:")

print("1. Price Distribution")
print("2. Rating Distribution")
print("3. Top 10 Categories")
print("4. Average Price by Category")
print("5. Price vs Rating")
print("6. Top 10 Most Expensive Books")

print("\nCharts saved in the 'plots' folder.")