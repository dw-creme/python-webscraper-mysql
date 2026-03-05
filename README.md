# 🚀 Python Web Scraper with MySQL Integration

A robust data pipeline built with Python that extracts real-time technology news and persists it into a structured MySQL relational database.

## 🛠️ Tech Stack
* **Language:** Python 3.13
* **Libraries:** BeautifulSoup4, Requests
* **Database:** MySQL
* **Driver:** mysql-connector-python

## 💡 Key Features
* **Automated Extraction:** Scrapes headlines and links from Y Combinator's Hacker News.
* **Relational Persistence:** Structured data storage using SQL.
* **Data Integrity:** Implements logic to check for existing records before insertion, preventing duplicate entries.
* **Read/Write Operations:** Includes scripts for both populating and querying the database.

## 🚀 How to Run
1. **Database Setup:** Run the `database.sql` script in your MySQL environment to create the schema.
2. **Environment:** Install dependencies using:
   ```bash
   pip install -r requirements.txt