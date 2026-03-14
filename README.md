# BooksToScrape-ETL-

## Project Description

This project implements a simple **ETL (Extract, Transform, Load) pipeline** using Python. The pipeline extracts book data from the **Books to Scrape** website, performs data transformation and cleaning, and loads the processed data into a PostgreSQL database.

The project demonstrates how a basic data pipeline can be built to collect data from the web and store it in a structured database for further analysis.

## Workflow

The pipeline consists of three main stages:

1. **Extract**
   Scrape book data from the website using web scraping techniques.

2. **Transform**
   Clean and transform the scraped data:

   * Convert book price to numeric format
   * Convert rating from text to numeric value
   * Normalize availability text

3. **Load**
   Insert the cleaned data into a PostgreSQL table.

## Technologies Used

* Python
* Requests
* BeautifulSoup
* PostgreSQL
* Psycopg2

## Project Structure

```
project/
│
├── scrape_book.py        # Scrapes book data from the website
├── clean_data.py         # Cleans and transforms scraped data
├── load_to_postgres.py   # Loads data into PostgreSQL
├── db_config.py          # Database connection configuration
└── main.py               # Runs the data pipeline
```

## How to Run

1. Clone the repository

```
git clone https://github.com/yourusername/your-repository-name.git
cd your-repository-name
```

2. Install dependencies

```
pip install requests
pip install beautifulsoup4
pip install psycopg2-binary
```

3. Configure the PostgreSQL connection in `db_config.py`

```
database="db_day26"
user="postgres"
password=""
```

4. Run the pipeline

```
python main.py
```

## Database Output

The pipeline will create and populate a table called:

```
books_data
```

Table schema:

| Column            | Type    |
| ----------------- | ------- |
| product_id        | SERIAL  |
| book_title        | TEXT    |
| book_price        | NUMERIC |
| book_rating       | INTEGER |
| book_availability | TEXT    |
