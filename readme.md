📚 Web Scraping & Books Dataset Analysis

An end-to-end data analytics project covering web scraping, exploratory data analysis (EDA), data visualization, and interactive dashboard development using Python and Tableau Public.

The project scrapes book information from a public website, creates a custom dataset, analyzes the data, and communicates the findings through visualizations and an interactive Tableau dashboard.

🎯 Project Objectives

Extract structured data from public web pages using Python.

Create a custom dataset for analysis.

Explore the dataset and identify trends and patterns.

Check data quality, missing values, and duplicates.

Create meaningful visualizations using Python.

Build an interactive Tableau dashboard.

Communicate findings through data storytelling.

🕷️ Task 1 — Web Scraping

The dataset was collected using Python, Requests, and BeautifulSoup.

The scraper navigates through multiple pages and extracts information about books.

Data Collected

Book Title

Price

Availability

Rating

Category

Product URL

The final dataset is stored in:

books_dataset.csv

Technologies

Python

Requests

BeautifulSoup

Pandas

Script

scraper.py

🔍 Task 2 — Exploratory Data Analysis

The scraped dataset was explored using Pandas to understand its structure, quality, and statistical characteristics.

Analysis Performed

Dataset dimensions and structure

Column names and data types

Missing-value analysis

Duplicate-value analysis

Descriptive statistics

Price analysis

Rating distribution

Category distribution

Price vs. rating relationship

Data-quality checks

Script

eda.py

📊 Task 3 — Data Visualization

The project uses Matplotlib and Seaborn to transform the analyzed data into visual insights.

Visualizations Created

Price Distribution — Shows how book prices are distributed.

Rating Distribution — Shows the frequency of different ratings.

Top 10 Categories — Highlights the categories with the most books.

Average Price by Category — Compares average prices across categories.

Price vs Rating — Shows the relationship between book prices and ratings.

Top 10 Most Expensive Books — Highlights the most expensive books.

All Python-generated charts are stored in:

plots/

Script

visualization.py

📈 Tableau Dashboard

An interactive dashboard was created using Tableau Public to provide a dynamic view of the dataset.

Dashboard Includes

Books by category

Average price by category

Rating distribution

Price vs. rating analysis

Top 10 most expensive books

Interactive filters

Key data insights

🔗 View the Dashboard

Open Interactive Tableau Dashboard

💡 Key Findings

The analysis was performed on a dataset containing 100 books.

Metric

Result

Number of books

100

Average price

£34.56

Average rating

2.93 / 5

Most common category

Sequential Art

Books in most common category

14

Cheapest book

Patience — £10.16

Most expensive book

The Death of Humanity: and the Case for Life — £58.11

Price–rating correlation

-0.122

Category Distribution

The most represented categories were:

Sequential Art — 14 books

Nonfiction — 12 books

Default — 9 books

Poetry — 7 books

Fiction — 5 books

Price vs Rating

The correlation between price and rating is -0.122, indicating a very weak negative relationship.

This suggests that, within this sample, a higher book rating does not necessarily correspond to a higher price.

Average price also decreased from approximately £35.52 for 1-star books to £30.01 for 5-star books.

📖 Data Storytelling

The visualizations turn the scraped data into a clearer story about book pricing, ratings, and category distribution.

The analysis suggests that rating is not a strong predictor of book price in this sample. Category-level differences and the distribution of books across categories provide additional context when comparing the dataset.

The Tableau dashboard makes these patterns easier to explore interactively.

Note: These findings describe the analyzed sample of 100 books and should not be generalized to the entire publishing industry.

🛠️ Technologies Used

Technology

Purpose

Python

Data collection and analysis

Requests

HTTP requests

BeautifulSoup

HTML parsing and web scraping

Pandas

Data cleaning and EDA

Matplotlib

Data visualization

Seaborn

Statistical visualization

Tableau Public

Interactive dashboard

Git & GitHub

Version control and project hosting

📁 Project Structure

web-scraping-books-dataset/
│
├── scraper.py
├── eda.py
├── visualization.py
├── books_dataset.csv
├── README.md
│
└── plots/
    ├── price_distribution.png
    ├── rating_distribution.png
    ├── top_categories.png
    ├── average_price_category.png
    ├── price_vs_rating.png
    └── most_expensive_books.png

🚀 How to Run

1. Clone the repository

git clone https://github.com/raieyanaziz/web-scraping-books-dataset.git
cd web-scraping-books-dataset

2. Install dependencies

pip install requests beautifulsoup4 pandas matplotlib seaborn

3. Run the scraper

python scraper.py

This generates:

books_dataset.csv

4. Run the EDA

python eda.py

5. Generate visualizations

python visualization.py

The charts will be saved in:

plots/

🔄 Project Workflow

Public Website
      ↓
Web Scraping
      ↓
Custom Dataset
      ↓
Exploratory Data Analysis
      ↓
Statistical Analysis
      ↓
Matplotlib + Seaborn
      ↓
Tableau Dashboard
      ↓
Data Storytelling

📌 Project Outcome

This project demonstrates an end-to-end data analytics workflow and practical experience with:

Web scraping

Data collection

Data cleaning

Exploratory data analysis

Statistical analysis

Data visualization

Tableau dashboard development

Data storytelling

Git and GitHub