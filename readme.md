# Web Scraping & Exploratory Data Analysis

A Python project that scrapes book data from **Books to Scrape**, cleans the collected dataset, and performs Exploratory Data Analysis (EDA) using Pandas, Matplotlib, and Seaborn.

## 📌 Project Overview

This project demonstrates an end-to-end data collection and analysis workflow:

**Web Scraping → Data Cleaning → Dataset Creation → Exploratory Data Analysis → Visualization**

The scraper collects book information from multiple pages and visits individual book pages to gather additional details.

## 🛠️ Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas
* Matplotlib
* Seaborn

## 📊 Data Collected

The final dataset contains:

* Book Title
* Price
* Availability
* Rating
* Category
* Product URL

The dataset contains **100 books** collected across multiple pages.

## 🕷️ Web Scraping

The scraper:

1. Sends HTTP requests to the website.
2. Parses HTML using BeautifulSoup.
3. Navigates through multiple pages.
4. Extracts book details from each listing.
5. Visits individual book pages to retrieve categories.
6. Cleans price and rating values.
7. Saves the final dataset as `books_dataset.csv`.

## 📈 Exploratory Data Analysis

The EDA explores:

* Dataset structure and data types
* Missing values
* Duplicate records
* Descriptive statistics
* Book price distribution
* Rating distribution
* Number of books by category
* Average price by category
* Relationship between price and rating
* Potential price outliers

### Visualizations

The project generates:

* Price distribution
* Rating distribution
* Books by category
* Average price by category
* Price vs. rating

All charts are saved in the `plots/` directory.

## 📁 Project Structure

```text
web-scraping-books-dataset/
│
├── scraper.py
├── eda.py
├── books_dataset.csv
├── README.md
│
└── plots/
    ├── price_distribution.png
    ├── rating_distribution.png
    ├── books_by_category.png
    ├── average_price_by_category.png
    └── price_vs_rating.png
```

## 🚀 How to Run

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas matplotlib seaborn
```

### Run the scraper

```bash
python scraper.py
```

This creates:

```text
books_dataset.csv
```

### Run the EDA

```bash
python eda.py
```

The analysis results are displayed in the terminal and the visualizations are saved inside the `plots/` folder.

## 🎯 Project Purpose

This project was created to practice:

* Web scraping
* HTML parsing
* Web navigation
* Data cleaning
* Pandas
* Exploratory Data Analysis
* Data visualization
* Dataset creation

## 📚 Data Source

The project uses [Books to Scrape](https://books.toscrape.com/), a website designed for practicing web scraping.
