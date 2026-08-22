# Web Scraping & Custom Dataset

A beginner-friendly web scraping project built with Python, BeautifulSoup, Requests, and Pandas.

## 📌 Project Overview

This project extracts book information from [Books to Scrape](https://books.toscrape.com/) and converts the collected data into a structured CSV dataset.

The scraper navigates through multiple pages and visits individual book pages to collect additional information.

## 🛠️ Technologies Used

* Python
* Requests
* BeautifulSoup
* Pandas

## 📊 Data Collected

The dataset contains:

* Book Title
* Price
* Availability
* Rating
* Category
* Product URL

## ⚙️ How It Works

1. Sends HTTP requests to the website.
2. Parses the HTML using BeautifulSoup.
3. Extracts book information from multiple pages.
4. Visits individual book pages to retrieve categories.
5. Cleans price and rating data.
6. Stores the results in a Pandas DataFrame.
7. Exports the final dataset as `books_dataset.csv`.

## 📁 Project Structure

```text
web-scraping-project/
│
├── scraper.py
├── books_dataset.csv
└── README.md
```

## 🚀 How to Run

Install the required libraries:

```bash
pip install requests beautifulsoup4 pandas
```

Then run:

```bash
python scraper.py
```

The scraped dataset will be saved as:

```text
books_dataset.csv
```

## 🎯 Purpose

This project was created to practice web scraping, HTML parsing, data cleaning, web navigation, and custom dataset creation using Python.
