import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

data = []

for page in range(1, 6):

    print("Scraping page:", page)

    url = f"https://books.toscrape.com/catalogue/page-{page}.html"

    response = requests.get(url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.select_one(".price_color").text

        availability = book.select_one(".availability").text.strip()

        rating = book.select_one(".star-rating")["class"][1]

        link = book.h3.a["href"]

        product_url = urljoin(url, link)

        # Visit individual book page
        book_response = requests.get(product_url, timeout=10)

        book_soup = BeautifulSoup(
            book_response.text,
            "html.parser"
        )

        # Get category
        breadcrumb = book_soup.select("ul.breadcrumb li")

        category = breadcrumb[2].text.strip()

        data.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "Category": category,
            "URL": product_url
        })


# Create DataFrame
df = pd.DataFrame(data)


# Clean price
df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .astype(float)
)


# Clean rating
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_map)


# Display
print(df.head())


# Save dataset
df.to_csv("books_dataset.csv", index=False, encoding="utf-8")

print("Total books scraped:", len(df))