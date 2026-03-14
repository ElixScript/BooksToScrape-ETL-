# main function untuk jalanin semuanya 
from scrape_book import scrape_books
from clean_data import transform_books
from load_to_postgres import load_books
from db_config import get_connection

def data_pipeline1():
    raw_data = scrape_books(1)
    cleaned_data = transform_books(raw_data)

    # print(cleaned_data)
    conn = get_connection()

    load_books(cleaned_data, conn)
    conn.close()

if __name__ == "__main__":
    data_pipeline1()