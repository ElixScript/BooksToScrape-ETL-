# ini untuk load datanya ke database 
def load_books(data, conn):
    cursor = conn.cursor()

    create_table = """
        CREATE TABLE IF NOT EXISTS books_data (
        product_id SERIAL PRIMARY KEY,
        book_title TEXT,
        book_price NUMERIC,
        book_rating INTEGER,
        book_availability TEXT
    );
    TRUNCATE TABLE books_data RESTART IDENTITY;
    """
    cursor.execute(create_table)

    insert_query = """
    INSERT INTO books_data
    (book_title, book_price, book_rating, book_availability)
    VALUES (%s, %s, %s, %s)
    """

    for row in data:
        cursor.execute(insert_query, (
            row["book_title"],
            row["book_price"],
            row["book_rating"],
            row["book_availability"]
        ))

    conn.commit()
    cursor.close()